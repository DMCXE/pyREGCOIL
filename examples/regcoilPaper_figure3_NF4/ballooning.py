from typing import Union
from pathlib import Path
import numpy as np
from simsopt.mhd import Vmec,QuasisymmetryRatioResidual
from simsopt._core import Optimizable
from simsopt._core.types import RealArray
from simsopt._core.util import  Struct, ObjectiveFailure

try:
    import cobravmec
except ImportError as e:
    raise ImportError(
        "COBRAVMEC package is required for COBRAVMECEXTENSION and COBRAVMECDATA classes. "
        "Please install cobravmec from https://github.com/DMCXE/pyCOBRAVMEC.git ")

from cobravmec import CobraRunner,run_ballooning,run_ballooning_from_data,load_wout
import os
import logging
logger = logging.getLogger(__name__)


class COBRAVMECEXTENSION(Optimizable):
    def __init__(self, vmec:Vmec, surfaces:Union[float, RealArray], 
                 k_w: int=10, k_th: int=1, 
                 init_zeta: list[float]=[0.0],
                 init_theta: list[float]=[0.0],
                 verbose: bool=False,
                 ):
        self.vmec = vmec
        self.k_w = k_w
        self.k_th = k_th
        self.init_zeta = init_zeta
        self.init_theta = init_theta
        self.verbose = verbose

        try:
            self.surfaces = list(surfaces)
        except:
            self.surfaces = [surfaces]

        super().__init__(depends_on=[vmec])
    
    def compute(self):
        vmec = self.vmec
        vmec.run()
        wout_extension = Path(vmec.output_file).stem.removeprefix("wout_")
        print(f"COBRAVMEC: running ballooning on {wout_extension}")
        ns = vmec.wout.ns
        s_norm = np.asarray(self.surfaces) # 0..1
        surfaces_idx = np.rint(s_norm * (ns - 1)).astype(int)  # s=1 -> ns-1
        surfaces_idx = np.clip(surfaces_idx, 0, ns-1)

        grate,radios,ierr = run_ballooning(
            extension=wout_extension,
            k_w=self.k_w,
            kth=self.k_th,
            init_zeta=self.init_zeta,
            init_theta=self.init_theta,
            surfaces=surfaces_idx,
            l_geom_input=True,
            l_tokamak_input=False,
            lscreen=self.verbose
        )
        # os.remove(vmec.output_file)
        self.cobra_s = radios
        self.cobra_grate = grate
        return self.cobra_s, self.cobra_grate
    
    def max_growth(self):
        '''
        Return the maximum growth rate in each surface.
        '''
        _,grate = self.compute()
        max_growth = np.max(grate, axis=(1,2)).flatten()  # max over theta,zeta
        return max_growth
    
    def growths(self):
        '''
        Return all growth rates flattened into a 1D array.
        '''
        _,grate = self.compute()
        return grate.flatten()


class COBRAVMECDATA(Optimizable):
    def __init__(self, vmec:Vmec, surfaces:Union[float, RealArray], 
                 k_w: int=10, k_th: int=1, 
                 init_zeta: list[float]=[0.0],
                 init_theta: list[float]=[0.0],
                 verbose: bool=False,
                 ):
        self.vmec = vmec
        self.k_w = k_w
        self.k_th = k_th
        self.init_zeta = init_zeta
        self.init_theta = init_theta
        self.verbose = verbose

        try:
            self.surfaces = list(surfaces)
        except:
            self.surfaces = [surfaces]

        super().__init__(depends_on=[vmec])
    
    def compute(self):
        """
        Run COBRA ballooning analysis using in-memory wout data.
        
        This method reads wout data directly from vmec.wout (Struct object)
        without requiring the wout file on disk, which is useful for MPI
        parallel optimization with keep_all_files=False.
        
        Only the group leader (proc0_groups) runs COBRA to avoid duplicate
        computation within each MPI group. Results are broadcast to all
        processes in the group.
        """
        vmec = self.vmec
        vmec.run()
        
        # Get MPI info from vmec
        mpi = vmec.mpi
        
        # Get extension for output naming (use a default if output_file not available)
        if hasattr(vmec, 'output_file') and vmec.output_file:
            wout_extension = Path(vmec.output_file).stem.removeprefix("wout_")
        else:
            wout_extension = "cobra_data"
        
        ns = vmec.wout.ns
        s_norm = np.asarray(self.surfaces) # 0..1
        surfaces_idx = np.rint(s_norm * (ns - 1)).astype(int)  # s=1 -> ns-1
        surfaces_idx = np.clip(surfaces_idx, 0, ns-1)
        
        nsurf = len(surfaces_idx)
        ntheta = len(self.init_theta)
        nzeta = len(self.init_zeta)

        # Only group leader runs COBRA to avoid duplicate computation
        if mpi is None or mpi.proc0_groups:
            if self.verbose:
                print(f"COBRAVMEC: running ballooning from memory data on {wout_extension}")
            
            # Use run_ballooning_from_data with vmec.wout directly
            grate, radios, ierr = run_ballooning_from_data(
                extension=wout_extension,
                k_w=self.k_w,
                kth=self.k_th,
                init_zeta=self.init_zeta,
                init_theta=self.init_theta,
                surfaces=surfaces_idx,
                l_geom_input=True,
                l_tokamak_input=False,
                wout_data=vmec.wout,
                lscreen=self.verbose
            )
            
            if ierr != 0:
                logger.warning(f"COBRA returned error code: {ierr}")
        else:
            # Non-leader processes: allocate empty arrays to receive broadcast
            grate = np.zeros((nsurf, ntheta, nzeta), dtype=np.float64)
            radios = np.zeros(nsurf, dtype=np.float64)
            ierr = 0
        
        # Broadcast results to all processes in the group
        if mpi is not None and mpi.comm_groups is not None:
            grate = mpi.comm_groups.bcast(grate, root=0)
            radios = mpi.comm_groups.bcast(radios, root=0)
        
        self.cobra_s = radios
        self.cobra_grate = grate
        return self.cobra_s, self.cobra_grate
    
    def max_growth(self,threshold:float=-1e-4):
        '''
        Return the maximum growth rate in each surface.
        '''
        _,grate = self.compute()
        max_growth = np.max(grate, axis=(1,2)).flatten()  # max over theta,zeta
        # ReLU
        max_growth = np.maximum(max_growth - threshold, 0.0)
        return max_growth
    
    def growths(self,threshold:float=-1e-4):
        '''
        Return all growth rates flattened into a 1D array.
        '''
        _,grate = self.compute()
        # ReLU
        grate = np.maximum(grate - threshold, 0.0)
        return grate.flatten()