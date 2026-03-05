from typing import Union
from pathlib import Path
import numpy as np
import numpy as np
from simsopt.mhd import Vmec
from simsopt._core import Optimizable
from simsopt._core.types import RealArray
from simsopt._core.util import  Struct, ObjectiveFailure

from regcoil import RegcoilContext
import os
import logging
logger = logging.getLogger(__name__)

class RegCoil(Optimizable):
    def __init__(self,
                 vmec: Vmec,
                 ntheta_plasma: int=64,
                 nzeta_plasma: int=64,
                 ntheta_coil: int=64,
                 nzeta_coil: int=64,
                 mpol_potential: int=24,
                 ntor_potential: int=24,
                 geometry_option_coil: int=2,
                 separation: float=0.15,
                 rule: str="hull",
                 max_threads: int=1,
                 verbose: bool=False,
                 ):
        self.vmec = vmec
        self.ntheta_plasma = ntheta_plasma
        self.nzeta_plasma = nzeta_plasma
        self.ntheta_coil = ntheta_coil
        self.nzeta_coil = nzeta_coil
        self.mpol_potential = mpol_potential
        self.ntor_potential = ntor_potential
        self.geometry_option_coil = geometry_option_coil
        self.separation = separation
        self.max_threads = max_threads
        self.rule = rule
        self.verbose = verbose
        if rule not in ["hull", "self-intersection"]:
            raise ValueError(f"Invalid rule: {rule}. Must be 'hull' or 'self-intersection'.")

        super().__init__(depends_on=[vmec])

    def compute(self):
        vmec = self.vmec
        vmec.run()

        # Get MPI info from vmec
        mpi = vmec.mpi

        if mpi is None or mpi.proc0_groups:
            ctx = RegcoilContext()
            ctx.set_params(
                general_option=1,
                nlambda=1,
                lambda_min=1.0e-50,
                lambda_max=1.0e-20,
                ntheta_plasma=self.ntheta_plasma,
                nzeta_plasma=self.nzeta_plasma,
                ntheta_coil=self.ntheta_coil,
                nzeta_coil=self.nzeta_coil,
                mpol_potential=self.mpol_potential,
                ntor_potential=self.ntor_potential,
                geometry_option_coil=self.geometry_option_coil,
                separation=self.separation,
                load_bnorm=False,  # or ctx.set_bnormal(...)
            )
            ctx.set_omp_num_threads(self.max_threads)
            ctx.set_vmec_wout(vmec, vmec_surface_option=2)  #
            if self.geometry_option_coil == 5:
                ctx.set_coil_surface_arc(
                    separation=self.separation,
                    mpol=self.mpol_potential,
                    ntor=self.ntor_potential,
                    pol_interp=2,
                    tor_interp=2,
                    lam_tikhonov=1e-5,
                    rule=self.rule, 
                    apply=True,  
                )
            ctx.validate_inputs()
            ctx.compute_lambda()
            ctx.build_geometry()
            ctx.read_bnorm()  # Allocates Bnormal arrays (zeros if load_bnorm=False).
            ctx.assemble_operators()
            ctx.solve(ilambda=1)
            ctx.diagnostics(ilambda=1)
            bn_total = ctx.raw.bnormal_total[:, :, -1]
            bn_total = np.abs(bn_total)
        else:
            bn_total = None
        
        # Broadcast results to all processes in the group
        if mpi is not None and mpi.comm_groups is not None:
            bn_total = mpi.comm_groups.bcast(bn_total, root=0)
        
        self.bn_total = bn_total
        if self.verbose:
            print('bn_total shape:', bn_total.shape)
            print('bn_total min, max:', bn_total.min(), bn_total.max())
        return self.bn_total
    
    def bnormal(self):
        bn_total = self.compute()
        return bn_total.flatten()
    

if __name__ == "__main__":
    vmec = Vmec("/Users/dmcxe/Downloads/wout_nfp2_PO_79_38_53_62_92_161_195_209_217_45_92_000_000019.nc")
    regcoil = RegCoil(vmec)
    bn_total = regcoil.bnormal()
    print("bn_total shape:", bn_total.shape)
    print("bn_total min, max:", bn_total.min(), bn_total.max())
