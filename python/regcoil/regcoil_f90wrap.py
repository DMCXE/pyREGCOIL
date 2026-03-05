from __future__ import print_function, absolute_import, division
from . import _regcoil_f90wrap
import f90wrap.runtime
import logging
import numpy
import warnings
import weakref

class Regcoil_Pywrap_Mod(f90wrap.runtime.FortranModule):
    """
    Module regcoil_pywrap_mod
    Defined at \
        /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
        lines 1-2104
    """
    @f90wrap.runtime.register_class("regcoil_f90wrap.regcoil_context")
    class regcoil_context(f90wrap.runtime.FortranDerivedType):
        """
        Type(name=regcoil_context)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 23-226
        """
        def __init__(self, handle=None):
            """
            Automatically generated constructor for regcoil_context
            
            self = Regcoil_Context()
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
                lines 23-226
            
            Returns
            -------
            this : Regcoil_Context
                Object to be constructed
            
            """
            f90wrap.runtime.FortranDerivedType.__init__(self)
            if isinstance(handle, numpy.ndarray) and handle.ndim == 1 and handle.dtype.num \
                == 5:
                self._handle = handle
                self._alloc = True
            else:
                result = \
                    _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_context_initialise()
                self._handle = result[0] if isinstance(result, tuple) else result
                self._alloc = True
            self._setup_finalizer()
        
        def _setup_finalizer(self):
            """Set up weak reference destructor to prevent Fortran memory leaks."""
            if self._alloc:
                destructor = getattr(_regcoil_f90wrap, \
                    "f90wrap_regcoil_pywrap_mod__regcoil_context_finalise")
                self._finalizer = weakref.finalize(self, destructor, self._handle)
        
        @property
        def general_option(self):
            """
            Element general_option ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                24
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__general_option(self._handle)
        
        @general_option.setter
        def general_option(self, general_option):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__general_option(self._handle, \
                general_option)
        
        @property
        def verbose(self):
            """
            Element verbose ftype=logical pytype=bool
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                25
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__verbose(self._handle)
        
        @verbose.setter
        def verbose(self, verbose):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__verbose(self._handle, verbose)
        
        @property
        def omp_num_threads(self):
            """
            Element omp_num_threads ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                26
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__omp_num_threads(self._handle)
        
        @omp_num_threads.setter
        def omp_num_threads(self, omp_num_threads):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__omp_num_threads(self._handle, \
                omp_num_threads)
        
        @property
        def regularization_term_option(self):
            """
            Element regularization_term_option ftype=character(len=200) pytype=str
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                27
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__regularization_term_option(self._handle)
        
        @regularization_term_option.setter
        def regularization_term_option(self, regularization_term_option):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__regularization_term_option(self._handle, \
                regularization_term_option)
        
        @property
        def ntheta_plasma(self):
            """
            Element ntheta_plasma ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                28
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__ntheta_plasma(self._handle)
        
        @ntheta_plasma.setter
        def ntheta_plasma(self, ntheta_plasma):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__ntheta_plasma(self._handle, \
                ntheta_plasma)
        
        @property
        def nzeta_plasma(self):
            """
            Element nzeta_plasma ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                29
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__nzeta_plasma(self._handle)
        
        @nzeta_plasma.setter
        def nzeta_plasma(self, nzeta_plasma):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__nzeta_plasma(self._handle, \
                nzeta_plasma)
        
        @property
        def nzetal_plasma(self):
            """
            Element nzetal_plasma ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                30
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__nzetal_plasma(self._handle)
        
        @nzetal_plasma.setter
        def nzetal_plasma(self, nzetal_plasma):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__nzetal_plasma(self._handle, \
                nzetal_plasma)
        
        @property
        def ntheta_coil(self):
            """
            Element ntheta_coil ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                31
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__ntheta_coil(self._handle)
        
        @ntheta_coil.setter
        def ntheta_coil(self, ntheta_coil):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__ntheta_coil(self._handle, \
                ntheta_coil)
        
        @property
        def nzeta_coil(self):
            """
            Element nzeta_coil ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                32
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__nzeta_coil(self._handle)
        
        @nzeta_coil.setter
        def nzeta_coil(self, nzeta_coil):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__nzeta_coil(self._handle, \
                nzeta_coil)
        
        @property
        def nzetal_coil(self):
            """
            Element nzetal_coil ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                33
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__nzetal_coil(self._handle)
        
        @nzetal_coil.setter
        def nzetal_coil(self, nzetal_coil):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__nzetal_coil(self._handle, \
                nzetal_coil)
        
        @property
        def geometry_option_plasma(self):
            """
            Element geometry_option_plasma ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                34
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__geometry_option_plasma(self._handle)
        
        @geometry_option_plasma.setter
        def geometry_option_plasma(self, geometry_option_plasma):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__geometry_option_plasma(self._handle, \
                geometry_option_plasma)
        
        @property
        def geometry_option_coil(self):
            """
            Element geometry_option_coil ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                35
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__geometry_option_coil(self._handle)
        
        @geometry_option_coil.setter
        def geometry_option_coil(self, geometry_option_coil):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__geometry_option_coil(self._handle, \
                geometry_option_coil)
        
        @property
        def r0_plasma(self):
            """
            Element r0_plasma ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                36
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__r0_plasma(self._handle)
        
        @r0_plasma.setter
        def r0_plasma(self, r0_plasma):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__r0_plasma(self._handle, \
                r0_plasma)
        
        @property
        def r0_coil(self):
            """
            Element r0_coil ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                37
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__r0_coil(self._handle)
        
        @r0_coil.setter
        def r0_coil(self, r0_coil):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__r0_coil(self._handle, r0_coil)
        
        @property
        def a_plasma(self):
            """
            Element a_plasma ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                38
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__a_plasma(self._handle)
        
        @a_plasma.setter
        def a_plasma(self, a_plasma):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__a_plasma(self._handle, a_plasma)
        
        @property
        def a_coil(self):
            """
            Element a_coil ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                39
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__a_coil(self._handle)
        
        @a_coil.setter
        def a_coil(self, a_coil):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__a_coil(self._handle, a_coil)
        
        @property
        def separation(self):
            """
            Element separation ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                40
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__separation(self._handle)
        
        @separation.setter
        def separation(self, separation):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__separation(self._handle, \
                separation)
        
        @property
        def wout_filename(self):
            """
            Element wout_filename ftype=character(len=200) pytype=str
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                41
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__wout_filename(self._handle)
        
        @wout_filename.setter
        def wout_filename(self, wout_filename):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__wout_filename(self._handle, \
                wout_filename)
        
        @property
        def shape_filename_plasma(self):
            """
            Element shape_filename_plasma ftype=character(len=200) pytype=str
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                42
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__shape_filename_plasma(self._handle)
        
        @shape_filename_plasma.setter
        def shape_filename_plasma(self, shape_filename_plasma):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__shape_filename_plasma(self._handle, \
                shape_filename_plasma)
        
        @property
        def nescin_filename(self):
            """
            Element nescin_filename ftype=character(len=200) pytype=str
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                43
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__nescin_filename(self._handle)
        
        @nescin_filename.setter
        def nescin_filename(self, nescin_filename):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__nescin_filename(self._handle, \
                nescin_filename)
        
        @property
        def nescout_filename(self):
            """
            Element nescout_filename ftype=character(len=200) pytype=str
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                44
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__nescout_filename(self._handle)
        
        @nescout_filename.setter
        def nescout_filename(self, nescout_filename):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__nescout_filename(self._handle, \
                nescout_filename)
        
        @property
        def efit_filename(self):
            """
            Element efit_filename ftype=character(len=200) pytype=str
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                45
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__efit_filename(self._handle)
        
        @efit_filename.setter
        def efit_filename(self, efit_filename):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__efit_filename(self._handle, \
                efit_filename)
        
        @property
        def output_filename(self):
            """
            Element output_filename ftype=character(len=200) pytype=str
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                46
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__output_filename(self._handle)
        
        @output_filename.setter
        def output_filename(self, output_filename):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__output_filename(self._handle, \
                output_filename)
        
        @property
        def dtheta_plasma(self):
            """
            Element dtheta_plasma ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                47
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__dtheta_plasma(self._handle)
        
        @dtheta_plasma.setter
        def dtheta_plasma(self, dtheta_plasma):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__dtheta_plasma(self._handle, \
                dtheta_plasma)
        
        @property
        def dzeta_plasma(self):
            """
            Element dzeta_plasma ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                48
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__dzeta_plasma(self._handle)
        
        @dzeta_plasma.setter
        def dzeta_plasma(self, dzeta_plasma):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__dzeta_plasma(self._handle, \
                dzeta_plasma)
        
        @property
        def dtheta_coil(self):
            """
            Element dtheta_coil ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                49
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__dtheta_coil(self._handle)
        
        @dtheta_coil.setter
        def dtheta_coil(self, dtheta_coil):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__dtheta_coil(self._handle, \
                dtheta_coil)
        
        @property
        def dzeta_coil(self):
            """
            Element dzeta_coil ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                50
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__dzeta_coil(self._handle)
        
        @dzeta_coil.setter
        def dzeta_coil(self, dzeta_coil):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__dzeta_coil(self._handle, \
                dzeta_coil)
        
        @property
        def mpol_potential(self):
            """
            Element mpol_potential ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                51
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__mpol_potential(self._handle)
        
        @mpol_potential.setter
        def mpol_potential(self, mpol_potential):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__mpol_potential(self._handle, \
                mpol_potential)
        
        @property
        def ntor_potential(self):
            """
            Element ntor_potential ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                52
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__ntor_potential(self._handle)
        
        @ntor_potential.setter
        def ntor_potential(self, ntor_potential):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__ntor_potential(self._handle, \
                ntor_potential)
        
        @property
        def mnmax_plasma(self):
            """
            Element mnmax_plasma ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                53
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__mnmax_plasma(self._handle)
        
        @mnmax_plasma.setter
        def mnmax_plasma(self, mnmax_plasma):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__mnmax_plasma(self._handle, \
                mnmax_plasma)
        
        @property
        def mnmax_coil(self):
            """
            Element mnmax_coil ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                54
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__mnmax_coil(self._handle)
        
        @mnmax_coil.setter
        def mnmax_coil(self, mnmax_coil):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__mnmax_coil(self._handle, \
                mnmax_coil)
        
        @property
        def mnmax_potential(self):
            """
            Element mnmax_potential ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                55
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__mnmax_potential(self._handle)
        
        @mnmax_potential.setter
        def mnmax_potential(self, mnmax_potential):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__mnmax_potential(self._handle, \
                mnmax_potential)
        
        @property
        def num_basis_functions(self):
            """
            Element num_basis_functions ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                56
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__num_basis_functions(self._handle)
        
        @num_basis_functions.setter
        def num_basis_functions(self, num_basis_functions):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__num_basis_functions(self._handle, \
                num_basis_functions)
        
        @property
        def nfp(self):
            """
            Element nfp ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                57
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__nfp(self._handle)
        
        @nfp.setter
        def nfp(self, nfp):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__nfp(self._handle, nfp)
        
        @property
        def lasym(self):
            """
            Element lasym ftype=logical pytype=bool
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                58
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__lasym(self._handle)
        
        @lasym.setter
        def lasym(self, lasym):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__lasym(self._handle, lasym)
        
        @property
        def max_mpol_coil(self):
            """
            Element max_mpol_coil ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                59
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__max_mpol_coil(self._handle)
        
        @max_mpol_coil.setter
        def max_mpol_coil(self, max_mpol_coil):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__max_mpol_coil(self._handle, \
                max_mpol_coil)
        
        @property
        def max_ntor_coil(self):
            """
            Element max_ntor_coil ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                60
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__max_ntor_coil(self._handle)
        
        @max_ntor_coil.setter
        def max_ntor_coil(self, max_ntor_coil):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__max_ntor_coil(self._handle, \
                max_ntor_coil)
        
        @property
        def mpol_coil_filter(self):
            """
            Element mpol_coil_filter ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                61
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__mpol_coil_filter(self._handle)
        
        @mpol_coil_filter.setter
        def mpol_coil_filter(self, mpol_coil_filter):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__mpol_coil_filter(self._handle, \
                mpol_coil_filter)
        
        @property
        def ntor_coil_filter(self):
            """
            Element ntor_coil_filter ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                62
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__ntor_coil_filter(self._handle)
        
        @ntor_coil_filter.setter
        def ntor_coil_filter(self, ntor_coil_filter):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__ntor_coil_filter(self._handle, \
                ntor_coil_filter)
        
        @property
        def save_level(self):
            """
            Element save_level ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                63
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__save_level(self._handle)
        
        @save_level.setter
        def save_level(self, save_level):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__save_level(self._handle, \
                save_level)
        
        @property
        def nfp_imposed(self):
            """
            Element nfp_imposed ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                64
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__nfp_imposed(self._handle)
        
        @nfp_imposed.setter
        def nfp_imposed(self, nfp_imposed):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__nfp_imposed(self._handle, \
                nfp_imposed)
        
        @property
        def symmetry_option(self):
            """
            Element symmetry_option ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                65
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__symmetry_option(self._handle)
        
        @symmetry_option.setter
        def symmetry_option(self, symmetry_option):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__symmetry_option(self._handle, \
                symmetry_option)
        
        @property
        def total_time(self):
            """
            Element total_time ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                66
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__total_time(self._handle)
        
        @total_time.setter
        def total_time(self, total_time):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__total_time(self._handle, \
                total_time)
        
        @property
        def efit_num_modes(self):
            """
            Element efit_num_modes ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                67
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__efit_num_modes(self._handle)
        
        @efit_num_modes.setter
        def efit_num_modes(self, efit_num_modes):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__efit_num_modes(self._handle, \
                efit_num_modes)
        
        @property
        def efit_psin(self):
            """
            Element efit_psin ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                68
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__efit_psin(self._handle)
        
        @efit_psin.setter
        def efit_psin(self, efit_psin):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__efit_psin(self._handle, \
                efit_psin)
        
        @property
        def constant_arclength_tolerance(self):
            """
            Element constant_arclength_tolerance ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                69
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__constant_arclength_tolerance(self._handle)
        
        @constant_arclength_tolerance.setter
        def constant_arclength_tolerance(self, constant_arclength_tolerance):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__constant_arclength_tolerance(self._handle, \
                constant_arclength_tolerance)
        
        @property
        def mpol_transform_refinement(self):
            """
            Element mpol_transform_refinement ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                70
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__mpol_transform_refinement(self._handle)
        
        @mpol_transform_refinement.setter
        def mpol_transform_refinement(self, mpol_transform_refinement):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__mpol_transform_refinement(self._handle, \
                mpol_transform_refinement)
        
        @property
        def ntor_transform_refinement(self):
            """
            Element ntor_transform_refinement ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                71
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__ntor_transform_refinement(self._handle)
        
        @ntor_transform_refinement.setter
        def ntor_transform_refinement(self, ntor_transform_refinement):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__ntor_transform_refinement(self._handle, \
                ntor_transform_refinement)
        
        @property
        def area_plasma(self):
            """
            Element area_plasma ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                72
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__area_plasma(self._handle)
        
        @area_plasma.setter
        def area_plasma(self, area_plasma):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__area_plasma(self._handle, \
                area_plasma)
        
        @property
        def area_coil(self):
            """
            Element area_coil ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                73
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__area_coil(self._handle)
        
        @area_coil.setter
        def area_coil(self, area_coil):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__area_coil(self._handle, \
                area_coil)
        
        @property
        def volume_plasma(self):
            """
            Element volume_plasma ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                74
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__volume_plasma(self._handle)
        
        @volume_plasma.setter
        def volume_plasma(self, volume_plasma):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__volume_plasma(self._handle, \
                volume_plasma)
        
        @property
        def volume_coil(self):
            """
            Element volume_coil ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                75
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__volume_coil(self._handle)
        
        @volume_coil.setter
        def volume_coil(self, volume_coil):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__volume_coil(self._handle, \
                volume_coil)
        
        @property
        def net_poloidal_current_amperes(self):
            """
            Element net_poloidal_current_amperes ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                76
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__net_poloidal_current_amperes(self._handle)
        
        @net_poloidal_current_amperes.setter
        def net_poloidal_current_amperes(self, net_poloidal_current_amperes):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__net_poloidal_current_amperes(self._handle, \
                net_poloidal_current_amperes)
        
        @property
        def net_toroidal_current_amperes(self):
            """
            Element net_toroidal_current_amperes ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                77
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__net_toroidal_current_amperes(self._handle)
        
        @net_toroidal_current_amperes.setter
        def net_toroidal_current_amperes(self, net_toroidal_current_amperes):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__net_toroidal_current_amperes(self._handle, \
                net_toroidal_current_amperes)
        
        @property
        def load_bnorm(self):
            """
            Element load_bnorm ftype=logical pytype=bool
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                78
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__load_bnorm(self._handle)
        
        @load_bnorm.setter
        def load_bnorm(self, load_bnorm):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__load_bnorm(self._handle, \
                load_bnorm)
        
        @property
        def bnorm_filename(self):
            """
            Element bnorm_filename ftype=character(len=200) pytype=str
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                79
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__bnorm_filename(self._handle)
        
        @bnorm_filename.setter
        def bnorm_filename(self, bnorm_filename):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__bnorm_filename(self._handle, \
                bnorm_filename)
        
        @property
        def curpol(self):
            """
            Element curpol ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                80
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__curpol(self._handle)
        
        @curpol.setter
        def curpol(self, curpol):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__curpol(self._handle, curpol)
        
        @property
        def nbf(self):
            """
            Element nbf ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                81
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__nbf(self._handle)
        
        @nbf.setter
        def nbf(self, nbf):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__nbf(self._handle, nbf)
        
        @property
        def nlambda(self):
            """
            Element nlambda ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                82
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__nlambda(self._handle)
        
        @nlambda.setter
        def nlambda(self, nlambda):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__nlambda(self._handle, nlambda)
        
        @property
        def lambda_min(self):
            """
            Element lambda_min ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                83
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__lambda_min(self._handle)
        
        @lambda_min.setter
        def lambda_min(self, lambda_min):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__lambda_min(self._handle, \
                lambda_min)
        
        @property
        def lambda_max(self):
            """
            Element lambda_max ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                84
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__lambda_max(self._handle)
        
        @lambda_max.setter
        def lambda_max(self, lambda_max):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__lambda_max(self._handle, \
                lambda_max)
        
        @property
        def lapack_info(self):
            """
            Element lapack_info ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                85
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__lapack_info(self._handle)
        
        @lapack_info.setter
        def lapack_info(self, lapack_info):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__lapack_info(self._handle, \
                lapack_info)
        
        @property
        def lapack_lwork(self):
            """
            Element lapack_lwork ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                86
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__lapack_lwork(self._handle)
        
        @lapack_lwork.setter
        def lapack_lwork(self, lapack_lwork):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__lapack_lwork(self._handle, \
                lapack_lwork)
        
        @property
        def target_value(self):
            """
            Element target_value ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                87
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__target_value(self._handle)
        
        @target_value.setter
        def target_value(self, target_value):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__target_value(self._handle, \
                target_value)
        
        @property
        def lambda_search_tolerance(self):
            """
            Element lambda_search_tolerance ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                88
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__lambda_search_tolerance(self._handle)
        
        @lambda_search_tolerance.setter
        def lambda_search_tolerance(self, lambda_search_tolerance):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__lambda_search_tolerance(self._handle, \
                lambda_search_tolerance)
        
        @property
        def exit_code(self):
            """
            Element exit_code ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                89
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__exit_code(self._handle)
        
        @exit_code.setter
        def exit_code(self, exit_code):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__exit_code(self._handle, \
                exit_code)
        
        @property
        def chi2_b_target(self):
            """
            Element chi2_b_target ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                90
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__chi2_b_target(self._handle)
        
        @chi2_b_target.setter
        def chi2_b_target(self, chi2_b_target):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__chi2_b_target(self._handle, \
                chi2_b_target)
        
        @property
        def fixed_norm_sensitivity_option(self):
            """
            Element fixed_norm_sensitivity_option ftype=logical pytype=bool
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                91
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__fixed_norm_sensitivity_option(self._handle)
        
        @fixed_norm_sensitivity_option.setter
        def fixed_norm_sensitivity_option(self, fixed_norm_sensitivity_option):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__fixed_norm_sensitivity_option(self._handle, \
                fixed_norm_sensitivity_option)
        
        @property
        def sensitivity_option(self):
            """
            Element sensitivity_option ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                92
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__sensitivity_option(self._handle)
        
        @sensitivity_option.setter
        def sensitivity_option(self, sensitivity_option):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__sensitivity_option(self._handle, \
                sensitivity_option)
        
        @property
        def sensitivity_symmetry_option(self):
            """
            Element sensitivity_symmetry_option ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                93
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__sensitivity_symmetry_option(self._handle)
        
        @sensitivity_symmetry_option.setter
        def sensitivity_symmetry_option(self, sensitivity_symmetry_option):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__sensitivity_symmetry_option(self._handle, \
                sensitivity_symmetry_option)
        
        @property
        def nmax_sensitivity(self):
            """
            Element nmax_sensitivity ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                94
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__nmax_sensitivity(self._handle)
        
        @nmax_sensitivity.setter
        def nmax_sensitivity(self, nmax_sensitivity):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__nmax_sensitivity(self._handle, \
                nmax_sensitivity)
        
        @property
        def mmax_sensitivity(self):
            """
            Element mmax_sensitivity ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                95
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__mmax_sensitivity(self._handle)
        
        @mmax_sensitivity.setter
        def mmax_sensitivity(self, mmax_sensitivity):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__mmax_sensitivity(self._handle, \
                mmax_sensitivity)
        
        @property
        def target_option_p(self):
            """
            Element target_option_p ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                96
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__target_option_p(self._handle)
        
        @target_option_p.setter
        def target_option_p(self, target_option_p):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__target_option_p(self._handle, \
                target_option_p)
        
        @property
        def coil_plasma_dist_lse_p(self):
            """
            Element coil_plasma_dist_lse_p ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                97
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__coil_plasma_dist_lse_p(self._handle)
        
        @coil_plasma_dist_lse_p.setter
        def coil_plasma_dist_lse_p(self, coil_plasma_dist_lse_p):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__coil_plasma_dist_lse_p(self._handle, \
                coil_plasma_dist_lse_p)
        
        @property
        def mnmax_sensitivity(self):
            """
            Element mnmax_sensitivity ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                98
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__mnmax_sensitivity(self._handle)
        
        @mnmax_sensitivity.setter
        def mnmax_sensitivity(self, mnmax_sensitivity):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__mnmax_sensitivity(self._handle, \
                mnmax_sensitivity)
        
        @property
        def nomega_coil(self):
            """
            Element nomega_coil ftype=integer  pytype=int32
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                99
            """
            return _regcoil_f90wrap.f90wrap_regcoil_context__get__nomega_coil(self._handle)
        
        @nomega_coil.setter
        def nomega_coil(self, nomega_coil):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__nomega_coil(self._handle, \
                nomega_coil)
        
        @property
        def coil_plasma_dist_min(self):
            """
            Element coil_plasma_dist_min ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                100
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__coil_plasma_dist_min(self._handle)
        
        @coil_plasma_dist_min.setter
        def coil_plasma_dist_min(self, coil_plasma_dist_min):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__coil_plasma_dist_min(self._handle, \
                coil_plasma_dist_min)
        
        @property
        def coil_plasma_dist_max(self):
            """
            Element coil_plasma_dist_max ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                101
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__coil_plasma_dist_max(self._handle)
        
        @coil_plasma_dist_max.setter
        def coil_plasma_dist_max(self, coil_plasma_dist_max):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__coil_plasma_dist_max(self._handle, \
                coil_plasma_dist_max)
        
        @property
        def coil_plasma_dist_min_lse(self):
            """
            Element coil_plasma_dist_min_lse ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                102
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__coil_plasma_dist_min_lse(self._handle)
        
        @coil_plasma_dist_min_lse.setter
        def coil_plasma_dist_min_lse(self, coil_plasma_dist_min_lse):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__coil_plasma_dist_min_lse(self._handle, \
                coil_plasma_dist_min_lse)
        
        @property
        def coil_plasma_dist_max_lse(self):
            """
            Element coil_plasma_dist_max_lse ftype=real(dp) pytype=float64
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                103
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__coil_plasma_dist_max_lse(self._handle)
        
        @coil_plasma_dist_max_lse.setter
        def coil_plasma_dist_max_lse(self, coil_plasma_dist_max_lse):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__coil_plasma_dist_max_lse(self._handle, \
                coil_plasma_dist_max_lse)
        
        @property
        def target_option(self):
            """
            Element target_option ftype=character(len=200) pytype=str
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                104
            """
            return \
                _regcoil_f90wrap.f90wrap_regcoil_context__get__target_option(self._handle)
        
        @target_option.setter
        def target_option(self, target_option):
            _regcoil_f90wrap.f90wrap_regcoil_context__set__target_option(self._handle, \
                target_option)
        
        @property
        def theta_plasma(self):
            """
            Element theta_plasma ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                105
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__theta_plasma(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            theta_plasma = self._arrays.get(array_hash)
            if theta_plasma is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if theta_plasma.ctypes.data != array_handle:
                    theta_plasma = None
            if theta_plasma is None:
                try:
                    theta_plasma = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__theta_plasma)
                except TypeError:
                    theta_plasma = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = theta_plasma
            return theta_plasma
        
        @theta_plasma.setter
        def theta_plasma(self, theta_plasma):
            self.theta_plasma[...] = theta_plasma
        
        @property
        def zeta_plasma(self):
            """
            Element zeta_plasma ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                106
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__zeta_plasma(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            zeta_plasma = self._arrays.get(array_hash)
            if zeta_plasma is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if zeta_plasma.ctypes.data != array_handle:
                    zeta_plasma = None
            if zeta_plasma is None:
                try:
                    zeta_plasma = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__zeta_plasma)
                except TypeError:
                    zeta_plasma = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = zeta_plasma
            return zeta_plasma
        
        @zeta_plasma.setter
        def zeta_plasma(self, zeta_plasma):
            self.zeta_plasma[...] = zeta_plasma
        
        @property
        def zetal_plasma(self):
            """
            Element zetal_plasma ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                107
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__zetal_plasma(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            zetal_plasma = self._arrays.get(array_hash)
            if zetal_plasma is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if zetal_plasma.ctypes.data != array_handle:
                    zetal_plasma = None
            if zetal_plasma is None:
                try:
                    zetal_plasma = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__zetal_plasma)
                except TypeError:
                    zetal_plasma = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = zetal_plasma
            return zetal_plasma
        
        @zetal_plasma.setter
        def zetal_plasma(self, zetal_plasma):
            self.zetal_plasma[...] = zetal_plasma
        
        @property
        def r_plasma(self):
            """
            Element r_plasma ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                108
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__r_plasma(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            r_plasma = self._arrays.get(array_hash)
            if r_plasma is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if r_plasma.ctypes.data != array_handle:
                    r_plasma = None
            if r_plasma is None:
                try:
                    r_plasma = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__r_plasma)
                except TypeError:
                    r_plasma = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = r_plasma
            return r_plasma
        
        @r_plasma.setter
        def r_plasma(self, r_plasma):
            self.r_plasma[...] = r_plasma
        
        @property
        def drdtheta_plasma(self):
            """
            Element drdtheta_plasma ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                109
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__drdtheta_plasma(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            drdtheta_plasma = self._arrays.get(array_hash)
            if drdtheta_plasma is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if drdtheta_plasma.ctypes.data != array_handle:
                    drdtheta_plasma = None
            if drdtheta_plasma is None:
                try:
                    drdtheta_plasma = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__drdtheta_plasma)
                except TypeError:
                    drdtheta_plasma = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = drdtheta_plasma
            return drdtheta_plasma
        
        @drdtheta_plasma.setter
        def drdtheta_plasma(self, drdtheta_plasma):
            self.drdtheta_plasma[...] = drdtheta_plasma
        
        @property
        def drdzeta_plasma(self):
            """
            Element drdzeta_plasma ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                110
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__drdzeta_plasma(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            drdzeta_plasma = self._arrays.get(array_hash)
            if drdzeta_plasma is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if drdzeta_plasma.ctypes.data != array_handle:
                    drdzeta_plasma = None
            if drdzeta_plasma is None:
                try:
                    drdzeta_plasma = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__drdzeta_plasma)
                except TypeError:
                    drdzeta_plasma = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = drdzeta_plasma
            return drdzeta_plasma
        
        @drdzeta_plasma.setter
        def drdzeta_plasma(self, drdzeta_plasma):
            self.drdzeta_plasma[...] = drdzeta_plasma
        
        @property
        def normal_plasma(self):
            """
            Element normal_plasma ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                111
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__normal_plasma(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            normal_plasma = self._arrays.get(array_hash)
            if normal_plasma is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if normal_plasma.ctypes.data != array_handle:
                    normal_plasma = None
            if normal_plasma is None:
                try:
                    normal_plasma = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__normal_plasma)
                except TypeError:
                    normal_plasma = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = normal_plasma
            return normal_plasma
        
        @normal_plasma.setter
        def normal_plasma(self, normal_plasma):
            self.normal_plasma[...] = normal_plasma
        
        @property
        def g(self):
            """
            Element g ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                112
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__g(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            g = self._arrays.get(array_hash)
            if g is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if g.ctypes.data != array_handle:
                    g = None
            if g is None:
                try:
                    g = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__g)
                except TypeError:
                    g = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = g
            return g
        
        @g.setter
        def g(self, g):
            self.g[...] = g
        
        @property
        def f_x(self):
            """
            Element f_x ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                113
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__f_x(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            f_x = self._arrays.get(array_hash)
            if f_x is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if f_x.ctypes.data != array_handle:
                    f_x = None
            if f_x is None:
                try:
                    f_x = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__f_x)
                except TypeError:
                    f_x = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = f_x
            return f_x
        
        @f_x.setter
        def f_x(self, f_x):
            self.f_x[...] = f_x
        
        @property
        def f_y(self):
            """
            Element f_y ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                114
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__f_y(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            f_y = self._arrays.get(array_hash)
            if f_y is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if f_y.ctypes.data != array_handle:
                    f_y = None
            if f_y is None:
                try:
                    f_y = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__f_y)
                except TypeError:
                    f_y = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = f_y
            return f_y
        
        @f_y.setter
        def f_y(self, f_y):
            self.f_y[...] = f_y
        
        @property
        def f_z(self):
            """
            Element f_z ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                115
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__f_z(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            f_z = self._arrays.get(array_hash)
            if f_z is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if f_z.ctypes.data != array_handle:
                    f_z = None
            if f_z is None:
                try:
                    f_z = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__f_z)
                except TypeError:
                    f_z = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = f_z
            return f_z
        
        @f_z.setter
        def f_z(self, f_z):
            self.f_z[...] = f_z
        
        @property
        def f_laplace_beltrami(self):
            """
            Element f_laplace_beltrami ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                116
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__f_laplace_beltrami(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            f_laplace_beltrami = self._arrays.get(array_hash)
            if f_laplace_beltrami is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if f_laplace_beltrami.ctypes.data != array_handle:
                    f_laplace_beltrami = None
            if f_laplace_beltrami is None:
                try:
                    f_laplace_beltrami = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__f_laplace_beltrami)
                except TypeError:
                    f_laplace_beltrami = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = f_laplace_beltrami
            return f_laplace_beltrami
        
        @f_laplace_beltrami.setter
        def f_laplace_beltrami(self, f_laplace_beltrami):
            self.f_laplace_beltrami[...] = f_laplace_beltrami
        
        @property
        def h(self):
            """
            Element h ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                117
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__h(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            h = self._arrays.get(array_hash)
            if h is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if h.ctypes.data != array_handle:
                    h = None
            if h is None:
                try:
                    h = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__h)
                except TypeError:
                    h = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = h
            return h
        
        @h.setter
        def h(self, h):
            self.h[...] = h
        
        @property
        def d_x(self):
            """
            Element d_x ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                118
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__d_x(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            d_x = self._arrays.get(array_hash)
            if d_x is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if d_x.ctypes.data != array_handle:
                    d_x = None
            if d_x is None:
                try:
                    d_x = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__d_x)
                except TypeError:
                    d_x = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = d_x
            return d_x
        
        @d_x.setter
        def d_x(self, d_x):
            self.d_x[...] = d_x
        
        @property
        def d_y(self):
            """
            Element d_y ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                119
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__d_y(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            d_y = self._arrays.get(array_hash)
            if d_y is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if d_y.ctypes.data != array_handle:
                    d_y = None
            if d_y is None:
                try:
                    d_y = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__d_y)
                except TypeError:
                    d_y = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = d_y
            return d_y
        
        @d_y.setter
        def d_y(self, d_y):
            self.d_y[...] = d_y
        
        @property
        def d_z(self):
            """
            Element d_z ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                120
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__d_z(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            d_z = self._arrays.get(array_hash)
            if d_z is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if d_z.ctypes.data != array_handle:
                    d_z = None
            if d_z is None:
                try:
                    d_z = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__d_z)
                except TypeError:
                    d_z = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = d_z
            return d_z
        
        @d_z.setter
        def d_z(self, d_z):
            self.d_z[...] = d_z
        
        @property
        def d_laplace_beltrami(self):
            """
            Element d_laplace_beltrami ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                121
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__d_laplace_beltrami(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            d_laplace_beltrami = self._arrays.get(array_hash)
            if d_laplace_beltrami is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if d_laplace_beltrami.ctypes.data != array_handle:
                    d_laplace_beltrami = None
            if d_laplace_beltrami is None:
                try:
                    d_laplace_beltrami = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__d_laplace_beltrami)
                except TypeError:
                    d_laplace_beltrami = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = d_laplace_beltrami
            return d_laplace_beltrami
        
        @d_laplace_beltrami.setter
        def d_laplace_beltrami(self, d_laplace_beltrami):
            self.d_laplace_beltrami[...] = d_laplace_beltrami
        
        @property
        def bnormal_from_plasma_current(self):
            """
            Element bnormal_from_plasma_current ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                122
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__bnormal_from_plasma_current(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            bnormal_from_plasma_current = self._arrays.get(array_hash)
            if bnormal_from_plasma_current is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if bnormal_from_plasma_current.ctypes.data != array_handle:
                    bnormal_from_plasma_current = None
            if bnormal_from_plasma_current is None:
                try:
                    bnormal_from_plasma_current = \
                        f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__bnormal_from_plasma_current)
                except TypeError:
                    bnormal_from_plasma_current = f90wrap.runtime.direct_c_array(array_type, \
                        array_shape, array_handle)
                self._arrays[array_hash] = bnormal_from_plasma_current
            return bnormal_from_plasma_current
        
        @bnormal_from_plasma_current.setter
        def bnormal_from_plasma_current(self, bnormal_from_plasma_current):
            self.bnormal_from_plasma_current[...] = bnormal_from_plasma_current
        
        @property
        def bnormal_from_net_coil_currents(self):
            """
            Element bnormal_from_net_coil_currents ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                123
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__bnormal_from_net_coil_currents(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            bnormal_from_net_coil_currents = self._arrays.get(array_hash)
            if bnormal_from_net_coil_currents is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if bnormal_from_net_coil_currents.ctypes.data != array_handle:
                    bnormal_from_net_coil_currents = None
            if bnormal_from_net_coil_currents is None:
                try:
                    bnormal_from_net_coil_currents = \
                        f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__bnormal_from_net_coil_currents)
                except TypeError:
                    bnormal_from_net_coil_currents = f90wrap.runtime.direct_c_array(array_type, \
                        array_shape, array_handle)
                self._arrays[array_hash] = bnormal_from_net_coil_currents
            return bnormal_from_net_coil_currents
        
        @bnormal_from_net_coil_currents.setter
        def bnormal_from_net_coil_currents(self, bnormal_from_net_coil_currents):
            self.bnormal_from_net_coil_currents[...] = bnormal_from_net_coil_currents
        
        @property
        def matrix_b(self):
            """
            Element matrix_b ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                124
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__matrix_b(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            matrix_b = self._arrays.get(array_hash)
            if matrix_b is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if matrix_b.ctypes.data != array_handle:
                    matrix_b = None
            if matrix_b is None:
                try:
                    matrix_b = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__matrix_b)
                except TypeError:
                    matrix_b = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = matrix_b
            return matrix_b
        
        @matrix_b.setter
        def matrix_b(self, matrix_b):
            self.matrix_b[...] = matrix_b
        
        @property
        def matrix_regularization(self):
            """
            Element matrix_regularization ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                125
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__matrix_regularization(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            matrix_regularization = self._arrays.get(array_hash)
            if matrix_regularization is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if matrix_regularization.ctypes.data != array_handle:
                    matrix_regularization = None
            if matrix_regularization is None:
                try:
                    matrix_regularization = \
                        f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__matrix_regularization)
                except TypeError:
                    matrix_regularization = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = matrix_regularization
            return matrix_regularization
        
        @matrix_regularization.setter
        def matrix_regularization(self, matrix_regularization):
            self.matrix_regularization[...] = matrix_regularization
        
        @property
        def inductance(self):
            """
            Element inductance ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                126
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__inductance(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            inductance = self._arrays.get(array_hash)
            if inductance is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if inductance.ctypes.data != array_handle:
                    inductance = None
            if inductance is None:
                try:
                    inductance = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__inductance)
                except TypeError:
                    inductance = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = inductance
            return inductance
        
        @inductance.setter
        def inductance(self, inductance):
            self.inductance[...] = inductance
        
        @property
        def single_valued_current_potential_mn(self):
            """
            Element single_valued_current_potential_mn ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                127
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__single_valued_current_poten73b6(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            single_valued_current_potential_mn = self._arrays.get(array_hash)
            if single_valued_current_potential_mn is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if single_valued_current_potential_mn.ctypes.data != array_handle:
                    single_valued_current_potential_mn = None
            if single_valued_current_potential_mn is None:
                try:
                    single_valued_current_potential_mn = \
                        f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__single_valued_current_poten73b6)
                except TypeError:
                    single_valued_current_potential_mn = f90wrap.runtime.direct_c_array(array_type, \
                        array_shape, array_handle)
                self._arrays[array_hash] = single_valued_current_potential_mn
            return single_valued_current_potential_mn
        
        @single_valued_current_potential_mn.setter
        def single_valued_current_potential_mn(self, \
            single_valued_current_potential_mn):
            self.single_valued_current_potential_mn[...] = \
                single_valued_current_potential_mn
        
        @property
        def single_valued_current_potential_thetazeta(self):
            """
            Element single_valued_current_potential_thetazeta ftype=real(dp) pytype=float \
                array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                128
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__single_valued_current_poten3989(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            single_valued_current_potential_thetazeta = self._arrays.get(array_hash)
            if single_valued_current_potential_thetazeta is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if single_valued_current_potential_thetazeta.ctypes.data != array_handle:
                    single_valued_current_potential_thetazeta = None
            if single_valued_current_potential_thetazeta is None:
                try:
                    single_valued_current_potential_thetazeta = \
                        f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__single_valued_current_poten3989)
                except TypeError:
                    single_valued_current_potential_thetazeta = \
                        f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = single_valued_current_potential_thetazeta
            return single_valued_current_potential_thetazeta
        
        @single_valued_current_potential_thetazeta.setter
        def single_valued_current_potential_thetazeta(self, \
            single_valued_current_potential_thetazeta):
            self.single_valued_current_potential_thetazeta[...] = \
                single_valued_current_potential_thetazeta
        
        @property
        def current_potential(self):
            """
            Element current_potential ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                129
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__current_potential(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            current_potential = self._arrays.get(array_hash)
            if current_potential is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if current_potential.ctypes.data != array_handle:
                    current_potential = None
            if current_potential is None:
                try:
                    current_potential = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__current_potential)
                except TypeError:
                    current_potential = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = current_potential
            return current_potential
        
        @current_potential.setter
        def current_potential(self, current_potential):
            self.current_potential[...] = current_potential
        
        @property
        def rhs_b(self):
            """
            Element rhs_b ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                130
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__rhs_b(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            rhs_b = self._arrays.get(array_hash)
            if rhs_b is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if rhs_b.ctypes.data != array_handle:
                    rhs_b = None
            if rhs_b is None:
                try:
                    rhs_b = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__rhs_b)
                except TypeError:
                    rhs_b = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = rhs_b
            return rhs_b
        
        @rhs_b.setter
        def rhs_b(self, rhs_b):
            self.rhs_b[...] = rhs_b
        
        @property
        def rhs_regularization(self):
            """
            Element rhs_regularization ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                131
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__rhs_regularization(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            rhs_regularization = self._arrays.get(array_hash)
            if rhs_regularization is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if rhs_regularization.ctypes.data != array_handle:
                    rhs_regularization = None
            if rhs_regularization is None:
                try:
                    rhs_regularization = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__rhs_regularization)
                except TypeError:
                    rhs_regularization = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = rhs_regularization
            return rhs_regularization
        
        @rhs_regularization.setter
        def rhs_regularization(self, rhs_regularization):
            self.rhs_regularization[...] = rhs_regularization
        
        @property
        def bnormal_total(self):
            """
            Element bnormal_total ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                132
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__bnormal_total(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            bnormal_total = self._arrays.get(array_hash)
            if bnormal_total is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if bnormal_total.ctypes.data != array_handle:
                    bnormal_total = None
            if bnormal_total is None:
                try:
                    bnormal_total = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__bnormal_total)
                except TypeError:
                    bnormal_total = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = bnormal_total
            return bnormal_total
        
        @bnormal_total.setter
        def bnormal_total(self, bnormal_total):
            self.bnormal_total[...] = bnormal_total
        
        @property
        def k2(self):
            """
            Element k2 ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                133
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__k2(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            k2 = self._arrays.get(array_hash)
            if k2 is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if k2.ctypes.data != array_handle:
                    k2 = None
            if k2 is None:
                try:
                    k2 = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__k2)
                except TypeError:
                    k2 = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = k2
            return k2
        
        @k2.setter
        def k2(self, k2):
            self.k2[...] = k2
        
        @property
        def laplace_beltrami2(self):
            """
            Element laplace_beltrami2 ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                134
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__laplace_beltrami2(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            laplace_beltrami2 = self._arrays.get(array_hash)
            if laplace_beltrami2 is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if laplace_beltrami2.ctypes.data != array_handle:
                    laplace_beltrami2 = None
            if laplace_beltrami2 is None:
                try:
                    laplace_beltrami2 = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__laplace_beltrami2)
                except TypeError:
                    laplace_beltrami2 = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = laplace_beltrami2
            return laplace_beltrami2
        
        @laplace_beltrami2.setter
        def laplace_beltrami2(self, laplace_beltrami2):
            self.laplace_beltrami2[...] = laplace_beltrami2
        
        @property
        def chi2_b(self):
            """
            Element chi2_b ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                135
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__chi2_b(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            chi2_b = self._arrays.get(array_hash)
            if chi2_b is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if chi2_b.ctypes.data != array_handle:
                    chi2_b = None
            if chi2_b is None:
                try:
                    chi2_b = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__chi2_b)
                except TypeError:
                    chi2_b = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = chi2_b
            return chi2_b
        
        @chi2_b.setter
        def chi2_b(self, chi2_b):
            self.chi2_b[...] = chi2_b
        
        @property
        def chi2_k(self):
            """
            Element chi2_k ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                136
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__chi2_k(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            chi2_k = self._arrays.get(array_hash)
            if chi2_k is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if chi2_k.ctypes.data != array_handle:
                    chi2_k = None
            if chi2_k is None:
                try:
                    chi2_k = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__chi2_k)
                except TypeError:
                    chi2_k = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = chi2_k
            return chi2_k
        
        @chi2_k.setter
        def chi2_k(self, chi2_k):
            self.chi2_k[...] = chi2_k
        
        @property
        def max_bnormal(self):
            """
            Element max_bnormal ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                137
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__max_bnormal(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            max_bnormal = self._arrays.get(array_hash)
            if max_bnormal is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if max_bnormal.ctypes.data != array_handle:
                    max_bnormal = None
            if max_bnormal is None:
                try:
                    max_bnormal = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__max_bnormal)
                except TypeError:
                    max_bnormal = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = max_bnormal
            return max_bnormal
        
        @max_bnormal.setter
        def max_bnormal(self, max_bnormal):
            self.max_bnormal[...] = max_bnormal
        
        @property
        def max_k(self):
            """
            Element max_k ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                138
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__max_k(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            max_k = self._arrays.get(array_hash)
            if max_k is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if max_k.ctypes.data != array_handle:
                    max_k = None
            if max_k is None:
                try:
                    max_k = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__max_k)
                except TypeError:
                    max_k = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = max_k
            return max_k
        
        @max_k.setter
        def max_k(self, max_k):
            self.max_k[...] = max_k
        
        @property
        def chi2_laplace_beltrami(self):
            """
            Element chi2_laplace_beltrami ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                139
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__chi2_laplace_beltrami(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            chi2_laplace_beltrami = self._arrays.get(array_hash)
            if chi2_laplace_beltrami is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if chi2_laplace_beltrami.ctypes.data != array_handle:
                    chi2_laplace_beltrami = None
            if chi2_laplace_beltrami is None:
                try:
                    chi2_laplace_beltrami = \
                        f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__chi2_laplace_beltrami)
                except TypeError:
                    chi2_laplace_beltrami = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = chi2_laplace_beltrami
            return chi2_laplace_beltrami
        
        @chi2_laplace_beltrami.setter
        def chi2_laplace_beltrami(self, chi2_laplace_beltrami):
            self.chi2_laplace_beltrami[...] = chi2_laplace_beltrami
        
        @property
        def lp_norm_k(self):
            """
            Element lp_norm_k ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                140
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__lp_norm_k(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            lp_norm_k = self._arrays.get(array_hash)
            if lp_norm_k is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if lp_norm_k.ctypes.data != array_handle:
                    lp_norm_k = None
            if lp_norm_k is None:
                try:
                    lp_norm_k = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__lp_norm_k)
                except TypeError:
                    lp_norm_k = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = lp_norm_k
            return lp_norm_k
        
        @lp_norm_k.setter
        def lp_norm_k(self, lp_norm_k):
            self.lp_norm_k[...] = lp_norm_k
        
        @property
        def max_k_lse(self):
            """
            Element max_k_lse ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                141
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__max_k_lse(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            max_k_lse = self._arrays.get(array_hash)
            if max_k_lse is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if max_k_lse.ctypes.data != array_handle:
                    max_k_lse = None
            if max_k_lse is None:
                try:
                    max_k_lse = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__max_k_lse)
                except TypeError:
                    max_k_lse = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = max_k_lse
            return max_k_lse
        
        @max_k_lse.setter
        def max_k_lse(self, max_k_lse):
            self.max_k_lse[...] = max_k_lse
        
        @property
        def theta_coil(self):
            """
            Element theta_coil ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                142
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__theta_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            theta_coil = self._arrays.get(array_hash)
            if theta_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if theta_coil.ctypes.data != array_handle:
                    theta_coil = None
            if theta_coil is None:
                try:
                    theta_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__theta_coil)
                except TypeError:
                    theta_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = theta_coil
            return theta_coil
        
        @theta_coil.setter
        def theta_coil(self, theta_coil):
            self.theta_coil[...] = theta_coil
        
        @property
        def zeta_coil(self):
            """
            Element zeta_coil ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                143
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__zeta_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            zeta_coil = self._arrays.get(array_hash)
            if zeta_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if zeta_coil.ctypes.data != array_handle:
                    zeta_coil = None
            if zeta_coil is None:
                try:
                    zeta_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__zeta_coil)
                except TypeError:
                    zeta_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = zeta_coil
            return zeta_coil
        
        @zeta_coil.setter
        def zeta_coil(self, zeta_coil):
            self.zeta_coil[...] = zeta_coil
        
        @property
        def zetal_coil(self):
            """
            Element zetal_coil ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                144
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__zetal_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            zetal_coil = self._arrays.get(array_hash)
            if zetal_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if zetal_coil.ctypes.data != array_handle:
                    zetal_coil = None
            if zetal_coil is None:
                try:
                    zetal_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__zetal_coil)
                except TypeError:
                    zetal_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = zetal_coil
            return zetal_coil
        
        @zetal_coil.setter
        def zetal_coil(self, zetal_coil):
            self.zetal_coil[...] = zetal_coil
        
        @property
        def r_coil(self):
            """
            Element r_coil ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                145
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__r_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            r_coil = self._arrays.get(array_hash)
            if r_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if r_coil.ctypes.data != array_handle:
                    r_coil = None
            if r_coil is None:
                try:
                    r_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__r_coil)
                except TypeError:
                    r_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = r_coil
            return r_coil
        
        @r_coil.setter
        def r_coil(self, r_coil):
            self.r_coil[...] = r_coil
        
        @property
        def drdtheta_coil(self):
            """
            Element drdtheta_coil ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                146
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__drdtheta_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            drdtheta_coil = self._arrays.get(array_hash)
            if drdtheta_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if drdtheta_coil.ctypes.data != array_handle:
                    drdtheta_coil = None
            if drdtheta_coil is None:
                try:
                    drdtheta_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__drdtheta_coil)
                except TypeError:
                    drdtheta_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = drdtheta_coil
            return drdtheta_coil
        
        @drdtheta_coil.setter
        def drdtheta_coil(self, drdtheta_coil):
            self.drdtheta_coil[...] = drdtheta_coil
        
        @property
        def drdzeta_coil(self):
            """
            Element drdzeta_coil ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                147
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__drdzeta_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            drdzeta_coil = self._arrays.get(array_hash)
            if drdzeta_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if drdzeta_coil.ctypes.data != array_handle:
                    drdzeta_coil = None
            if drdzeta_coil is None:
                try:
                    drdzeta_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__drdzeta_coil)
                except TypeError:
                    drdzeta_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = drdzeta_coil
            return drdzeta_coil
        
        @drdzeta_coil.setter
        def drdzeta_coil(self, drdzeta_coil):
            self.drdzeta_coil[...] = drdzeta_coil
        
        @property
        def normal_coil(self):
            """
            Element normal_coil ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                148
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__normal_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            normal_coil = self._arrays.get(array_hash)
            if normal_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if normal_coil.ctypes.data != array_handle:
                    normal_coil = None
            if normal_coil is None:
                try:
                    normal_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__normal_coil)
                except TypeError:
                    normal_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = normal_coil
            return normal_coil
        
        @normal_coil.setter
        def normal_coil(self, normal_coil):
            self.normal_coil[...] = normal_coil
        
        @property
        def d2rdtheta2_coil(self):
            """
            Element d2rdtheta2_coil ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                149
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__d2rdtheta2_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            d2rdtheta2_coil = self._arrays.get(array_hash)
            if d2rdtheta2_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if d2rdtheta2_coil.ctypes.data != array_handle:
                    d2rdtheta2_coil = None
            if d2rdtheta2_coil is None:
                try:
                    d2rdtheta2_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__d2rdtheta2_coil)
                except TypeError:
                    d2rdtheta2_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = d2rdtheta2_coil
            return d2rdtheta2_coil
        
        @d2rdtheta2_coil.setter
        def d2rdtheta2_coil(self, d2rdtheta2_coil):
            self.d2rdtheta2_coil[...] = d2rdtheta2_coil
        
        @property
        def d2rdthetadzeta_coil(self):
            """
            Element d2rdthetadzeta_coil ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                150
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__d2rdthetadzeta_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            d2rdthetadzeta_coil = self._arrays.get(array_hash)
            if d2rdthetadzeta_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if d2rdthetadzeta_coil.ctypes.data != array_handle:
                    d2rdthetadzeta_coil = None
            if d2rdthetadzeta_coil is None:
                try:
                    d2rdthetadzeta_coil = \
                        f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__d2rdthetadzeta_coil)
                except TypeError:
                    d2rdthetadzeta_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = d2rdthetadzeta_coil
            return d2rdthetadzeta_coil
        
        @d2rdthetadzeta_coil.setter
        def d2rdthetadzeta_coil(self, d2rdthetadzeta_coil):
            self.d2rdthetadzeta_coil[...] = d2rdthetadzeta_coil
        
        @property
        def d2rdzeta2_coil(self):
            """
            Element d2rdzeta2_coil ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                151
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__d2rdzeta2_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            d2rdzeta2_coil = self._arrays.get(array_hash)
            if d2rdzeta2_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if d2rdzeta2_coil.ctypes.data != array_handle:
                    d2rdzeta2_coil = None
            if d2rdzeta2_coil is None:
                try:
                    d2rdzeta2_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__d2rdzeta2_coil)
                except TypeError:
                    d2rdzeta2_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = d2rdzeta2_coil
            return d2rdzeta2_coil
        
        @d2rdzeta2_coil.setter
        def d2rdzeta2_coil(self, d2rdzeta2_coil):
            self.d2rdzeta2_coil[...] = d2rdzeta2_coil
        
        @property
        def norm_normal_plasma(self):
            """
            Element norm_normal_plasma ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                152
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__norm_normal_plasma(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            norm_normal_plasma = self._arrays.get(array_hash)
            if norm_normal_plasma is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if norm_normal_plasma.ctypes.data != array_handle:
                    norm_normal_plasma = None
            if norm_normal_plasma is None:
                try:
                    norm_normal_plasma = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__norm_normal_plasma)
                except TypeError:
                    norm_normal_plasma = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = norm_normal_plasma
            return norm_normal_plasma
        
        @norm_normal_plasma.setter
        def norm_normal_plasma(self, norm_normal_plasma):
            self.norm_normal_plasma[...] = norm_normal_plasma
        
        @property
        def norm_normal_coil(self):
            """
            Element norm_normal_coil ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                153
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__norm_normal_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            norm_normal_coil = self._arrays.get(array_hash)
            if norm_normal_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if norm_normal_coil.ctypes.data != array_handle:
                    norm_normal_coil = None
            if norm_normal_coil is None:
                try:
                    norm_normal_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__norm_normal_coil)
                except TypeError:
                    norm_normal_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = norm_normal_coil
            return norm_normal_coil
        
        @norm_normal_coil.setter
        def norm_normal_coil(self, norm_normal_coil):
            self.norm_normal_coil[...] = norm_normal_coil
        
        @property
        def basis_functions(self):
            """
            Element basis_functions ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                154
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__basis_functions(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            basis_functions = self._arrays.get(array_hash)
            if basis_functions is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if basis_functions.ctypes.data != array_handle:
                    basis_functions = None
            if basis_functions is None:
                try:
                    basis_functions = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__basis_functions)
                except TypeError:
                    basis_functions = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = basis_functions
            return basis_functions
        
        @basis_functions.setter
        def basis_functions(self, basis_functions):
            self.basis_functions[...] = basis_functions
        
        @property
        def xm_plasma(self):
            """
            Element xm_plasma ftype=integer pytype=int array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                155
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__xm_plasma(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            xm_plasma = self._arrays.get(array_hash)
            if xm_plasma is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if xm_plasma.ctypes.data != array_handle:
                    xm_plasma = None
            if xm_plasma is None:
                try:
                    xm_plasma = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__xm_plasma)
                except TypeError:
                    xm_plasma = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = xm_plasma
            return xm_plasma
        
        @xm_plasma.setter
        def xm_plasma(self, xm_plasma):
            self.xm_plasma[...] = xm_plasma
        
        @property
        def xn_plasma(self):
            """
            Element xn_plasma ftype=integer pytype=int array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                156
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__xn_plasma(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            xn_plasma = self._arrays.get(array_hash)
            if xn_plasma is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if xn_plasma.ctypes.data != array_handle:
                    xn_plasma = None
            if xn_plasma is None:
                try:
                    xn_plasma = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__xn_plasma)
                except TypeError:
                    xn_plasma = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = xn_plasma
            return xn_plasma
        
        @xn_plasma.setter
        def xn_plasma(self, xn_plasma):
            self.xn_plasma[...] = xn_plasma
        
        @property
        def xm_coil(self):
            """
            Element xm_coil ftype=integer pytype=int array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                157
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__xm_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            xm_coil = self._arrays.get(array_hash)
            if xm_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if xm_coil.ctypes.data != array_handle:
                    xm_coil = None
            if xm_coil is None:
                try:
                    xm_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__xm_coil)
                except TypeError:
                    xm_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = xm_coil
            return xm_coil
        
        @xm_coil.setter
        def xm_coil(self, xm_coil):
            self.xm_coil[...] = xm_coil
        
        @property
        def xn_coil(self):
            """
            Element xn_coil ftype=integer pytype=int array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                158
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__xn_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            xn_coil = self._arrays.get(array_hash)
            if xn_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if xn_coil.ctypes.data != array_handle:
                    xn_coil = None
            if xn_coil is None:
                try:
                    xn_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__xn_coil)
                except TypeError:
                    xn_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = xn_coil
            return xn_coil
        
        @xn_coil.setter
        def xn_coil(self, xn_coil):
            self.xn_coil[...] = xn_coil
        
        @property
        def xm_potential(self):
            """
            Element xm_potential ftype=integer pytype=int array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                159
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__xm_potential(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            xm_potential = self._arrays.get(array_hash)
            if xm_potential is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if xm_potential.ctypes.data != array_handle:
                    xm_potential = None
            if xm_potential is None:
                try:
                    xm_potential = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__xm_potential)
                except TypeError:
                    xm_potential = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = xm_potential
            return xm_potential
        
        @xm_potential.setter
        def xm_potential(self, xm_potential):
            self.xm_potential[...] = xm_potential
        
        @property
        def xn_potential(self):
            """
            Element xn_potential ftype=integer pytype=int array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                160
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__xn_potential(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            xn_potential = self._arrays.get(array_hash)
            if xn_potential is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if xn_potential.ctypes.data != array_handle:
                    xn_potential = None
            if xn_potential is None:
                try:
                    xn_potential = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__xn_potential)
                except TypeError:
                    xn_potential = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = xn_potential
            return xn_potential
        
        @xn_potential.setter
        def xn_potential(self, xn_potential):
            self.xn_potential[...] = xn_potential
        
        @property
        def rmns_plasma(self):
            """
            Element rmns_plasma ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                161
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__rmns_plasma(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            rmns_plasma = self._arrays.get(array_hash)
            if rmns_plasma is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if rmns_plasma.ctypes.data != array_handle:
                    rmns_plasma = None
            if rmns_plasma is None:
                try:
                    rmns_plasma = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__rmns_plasma)
                except TypeError:
                    rmns_plasma = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = rmns_plasma
            return rmns_plasma
        
        @rmns_plasma.setter
        def rmns_plasma(self, rmns_plasma):
            self.rmns_plasma[...] = rmns_plasma
        
        @property
        def zmnc_plasma(self):
            """
            Element zmnc_plasma ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                162
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__zmnc_plasma(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            zmnc_plasma = self._arrays.get(array_hash)
            if zmnc_plasma is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if zmnc_plasma.ctypes.data != array_handle:
                    zmnc_plasma = None
            if zmnc_plasma is None:
                try:
                    zmnc_plasma = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__zmnc_plasma)
                except TypeError:
                    zmnc_plasma = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = zmnc_plasma
            return zmnc_plasma
        
        @zmnc_plasma.setter
        def zmnc_plasma(self, zmnc_plasma):
            self.zmnc_plasma[...] = zmnc_plasma
        
        @property
        def rmnc_plasma(self):
            """
            Element rmnc_plasma ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                163
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__rmnc_plasma(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            rmnc_plasma = self._arrays.get(array_hash)
            if rmnc_plasma is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if rmnc_plasma.ctypes.data != array_handle:
                    rmnc_plasma = None
            if rmnc_plasma is None:
                try:
                    rmnc_plasma = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__rmnc_plasma)
                except TypeError:
                    rmnc_plasma = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = rmnc_plasma
            return rmnc_plasma
        
        @rmnc_plasma.setter
        def rmnc_plasma(self, rmnc_plasma):
            self.rmnc_plasma[...] = rmnc_plasma
        
        @property
        def zmns_plasma(self):
            """
            Element zmns_plasma ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                164
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__zmns_plasma(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            zmns_plasma = self._arrays.get(array_hash)
            if zmns_plasma is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if zmns_plasma.ctypes.data != array_handle:
                    zmns_plasma = None
            if zmns_plasma is None:
                try:
                    zmns_plasma = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__zmns_plasma)
                except TypeError:
                    zmns_plasma = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = zmns_plasma
            return zmns_plasma
        
        @zmns_plasma.setter
        def zmns_plasma(self, zmns_plasma):
            self.zmns_plasma[...] = zmns_plasma
        
        @property
        def rmns_coil(self):
            """
            Element rmns_coil ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                165
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__rmns_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            rmns_coil = self._arrays.get(array_hash)
            if rmns_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if rmns_coil.ctypes.data != array_handle:
                    rmns_coil = None
            if rmns_coil is None:
                try:
                    rmns_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__rmns_coil)
                except TypeError:
                    rmns_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = rmns_coil
            return rmns_coil
        
        @rmns_coil.setter
        def rmns_coil(self, rmns_coil):
            self.rmns_coil[...] = rmns_coil
        
        @property
        def zmnc_coil(self):
            """
            Element zmnc_coil ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                166
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__zmnc_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            zmnc_coil = self._arrays.get(array_hash)
            if zmnc_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if zmnc_coil.ctypes.data != array_handle:
                    zmnc_coil = None
            if zmnc_coil is None:
                try:
                    zmnc_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__zmnc_coil)
                except TypeError:
                    zmnc_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = zmnc_coil
            return zmnc_coil
        
        @zmnc_coil.setter
        def zmnc_coil(self, zmnc_coil):
            self.zmnc_coil[...] = zmnc_coil
        
        @property
        def rmnc_coil(self):
            """
            Element rmnc_coil ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                167
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__rmnc_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            rmnc_coil = self._arrays.get(array_hash)
            if rmnc_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if rmnc_coil.ctypes.data != array_handle:
                    rmnc_coil = None
            if rmnc_coil is None:
                try:
                    rmnc_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__rmnc_coil)
                except TypeError:
                    rmnc_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = rmnc_coil
            return rmnc_coil
        
        @rmnc_coil.setter
        def rmnc_coil(self, rmnc_coil):
            self.rmnc_coil[...] = rmnc_coil
        
        @property
        def zmns_coil(self):
            """
            Element zmns_coil ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                168
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__zmns_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            zmns_coil = self._arrays.get(array_hash)
            if zmns_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if zmns_coil.ctypes.data != array_handle:
                    zmns_coil = None
            if zmns_coil is None:
                try:
                    zmns_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__zmns_coil)
                except TypeError:
                    zmns_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = zmns_coil
            return zmns_coil
        
        @zmns_coil.setter
        def zmns_coil(self, zmns_coil):
            self.zmns_coil[...] = zmns_coil
        
        @property
        def bfn(self):
            """
            Element bfn ftype=integer pytype=int array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                169
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__bfn(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            bfn = self._arrays.get(array_hash)
            if bfn is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if bfn.ctypes.data != array_handle:
                    bfn = None
            if bfn is None:
                try:
                    bfn = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__bfn)
                except TypeError:
                    bfn = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = bfn
            return bfn
        
        @bfn.setter
        def bfn(self, bfn):
            self.bfn[...] = bfn
        
        @property
        def bfm(self):
            """
            Element bfm ftype=integer pytype=int array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                170
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__bfm(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            bfm = self._arrays.get(array_hash)
            if bfm is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if bfm.ctypes.data != array_handle:
                    bfm = None
            if bfm is None:
                try:
                    bfm = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__bfm)
                except TypeError:
                    bfm = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = bfm
            return bfm
        
        @bfm.setter
        def bfm(self, bfm):
            self.bfm[...] = bfm
        
        @property
        def bfs(self):
            """
            Element bfs ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                171
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__bfs(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            bfs = self._arrays.get(array_hash)
            if bfs is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if bfs.ctypes.data != array_handle:
                    bfs = None
            if bfs is None:
                try:
                    bfs = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__bfs)
                except TypeError:
                    bfs = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = bfs
            return bfs
        
        @bfs.setter
        def bfs(self, bfs):
            self.bfs[...] = bfs
        
        @property
        def bfc(self):
            """
            Element bfc ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                172
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__bfc(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            bfc = self._arrays.get(array_hash)
            if bfc is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if bfc.ctypes.data != array_handle:
                    bfc = None
            if bfc is None:
                try:
                    bfc = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__bfc)
                except TypeError:
                    bfc = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = bfc
            return bfc
        
        @bfc.setter
        def bfc(self, bfc):
            self.bfc[...] = bfc
        
        @property
        def lambda_(self):
            """
            Element lambda_ ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                173
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__lambda_(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            lambda_ = self._arrays.get(array_hash)
            if lambda_ is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if lambda_.ctypes.data != array_handle:
                    lambda_ = None
            if lambda_ is None:
                try:
                    lambda_ = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__lambda_)
                except TypeError:
                    lambda_ = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = lambda_
            return lambda_
        
        @lambda_.setter
        def lambda_(self, lambda_):
            self.lambda_[...] = lambda_
        
        @property
        def matrix(self):
            """
            Element matrix ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                174
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__matrix(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            matrix = self._arrays.get(array_hash)
            if matrix is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if matrix.ctypes.data != array_handle:
                    matrix = None
            if matrix is None:
                try:
                    matrix = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__matrix)
                except TypeError:
                    matrix = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = matrix
            return matrix
        
        @matrix.setter
        def matrix(self, matrix):
            self.matrix[...] = matrix
        
        @property
        def this_current_potential(self):
            """
            Element this_current_potential ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                175
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__this_current_potential(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            this_current_potential = self._arrays.get(array_hash)
            if this_current_potential is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if this_current_potential.ctypes.data != array_handle:
                    this_current_potential = None
            if this_current_potential is None:
                try:
                    this_current_potential = \
                        f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__this_current_potential)
                except TypeError:
                    this_current_potential = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = this_current_potential
            return this_current_potential
        
        @this_current_potential.setter
        def this_current_potential(self, this_current_potential):
            self.this_current_potential[...] = this_current_potential
        
        @property
        def rhs(self):
            """
            Element rhs ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                176
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__rhs(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            rhs = self._arrays.get(array_hash)
            if rhs is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if rhs.ctypes.data != array_handle:
                    rhs = None
            if rhs is None:
                try:
                    rhs = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__rhs)
                except TypeError:
                    rhs = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = rhs
            return rhs
        
        @rhs.setter
        def rhs(self, rhs):
            self.rhs[...] = rhs
        
        @property
        def solution(self):
            """
            Element solution ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                177
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__solution(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            solution = self._arrays.get(array_hash)
            if solution is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if solution.ctypes.data != array_handle:
                    solution = None
            if solution is None:
                try:
                    solution = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__solution)
                except TypeError:
                    solution = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = solution
            return solution
        
        @solution.setter
        def solution(self, solution):
            self.solution[...] = solution
        
        @property
        def kdifference_x(self):
            """
            Element kdifference_x ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                178
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__kdifference_x(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            kdifference_x = self._arrays.get(array_hash)
            if kdifference_x is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if kdifference_x.ctypes.data != array_handle:
                    kdifference_x = None
            if kdifference_x is None:
                try:
                    kdifference_x = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__kdifference_x)
                except TypeError:
                    kdifference_x = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = kdifference_x
            return kdifference_x
        
        @kdifference_x.setter
        def kdifference_x(self, kdifference_x):
            self.kdifference_x[...] = kdifference_x
        
        @property
        def kdifference_y(self):
            """
            Element kdifference_y ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                179
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__kdifference_y(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            kdifference_y = self._arrays.get(array_hash)
            if kdifference_y is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if kdifference_y.ctypes.data != array_handle:
                    kdifference_y = None
            if kdifference_y is None:
                try:
                    kdifference_y = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__kdifference_y)
                except TypeError:
                    kdifference_y = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = kdifference_y
            return kdifference_y
        
        @kdifference_y.setter
        def kdifference_y(self, kdifference_y):
            self.kdifference_y[...] = kdifference_y
        
        @property
        def kdifference_z(self):
            """
            Element kdifference_z ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                180
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__kdifference_z(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            kdifference_z = self._arrays.get(array_hash)
            if kdifference_z is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if kdifference_z.ctypes.data != array_handle:
                    kdifference_z = None
            if kdifference_z is None:
                try:
                    kdifference_z = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__kdifference_z)
                except TypeError:
                    kdifference_z = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = kdifference_z
            return kdifference_z
        
        @kdifference_z.setter
        def kdifference_z(self, kdifference_z):
            self.kdifference_z[...] = kdifference_z
        
        @property
        def kdifference_laplace_beltrami(self):
            """
            Element kdifference_laplace_beltrami ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                181
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__kdifference_laplace_beltrami(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            kdifference_laplace_beltrami = self._arrays.get(array_hash)
            if kdifference_laplace_beltrami is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if kdifference_laplace_beltrami.ctypes.data != array_handle:
                    kdifference_laplace_beltrami = None
            if kdifference_laplace_beltrami is None:
                try:
                    kdifference_laplace_beltrami = \
                        f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__kdifference_laplace_beltrami)
                except TypeError:
                    kdifference_laplace_beltrami = f90wrap.runtime.direct_c_array(array_type, \
                        array_shape, array_handle)
                self._arrays[array_hash] = kdifference_laplace_beltrami
            return kdifference_laplace_beltrami
        
        @kdifference_laplace_beltrami.setter
        def kdifference_laplace_beltrami(self, kdifference_laplace_beltrami):
            self.kdifference_laplace_beltrami[...] = kdifference_laplace_beltrami
        
        @property
        def this_k2_times_n(self):
            """
            Element this_k2_times_n ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                182
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__this_k2_times_n(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            this_k2_times_n = self._arrays.get(array_hash)
            if this_k2_times_n is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if this_k2_times_n.ctypes.data != array_handle:
                    this_k2_times_n = None
            if this_k2_times_n is None:
                try:
                    this_k2_times_n = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__this_k2_times_n)
                except TypeError:
                    this_k2_times_n = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = this_k2_times_n
            return this_k2_times_n
        
        @this_k2_times_n.setter
        def this_k2_times_n(self, this_k2_times_n):
            self.this_k2_times_n[...] = this_k2_times_n
        
        @property
        def this_laplace_beltrami2_times_n(self):
            """
            Element this_laplace_beltrami2_times_n ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                183
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__this_laplace_beltrami2_times_n(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            this_laplace_beltrami2_times_n = self._arrays.get(array_hash)
            if this_laplace_beltrami2_times_n is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if this_laplace_beltrami2_times_n.ctypes.data != array_handle:
                    this_laplace_beltrami2_times_n = None
            if this_laplace_beltrami2_times_n is None:
                try:
                    this_laplace_beltrami2_times_n = \
                        f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__this_laplace_beltrami2_times_n)
                except TypeError:
                    this_laplace_beltrami2_times_n = f90wrap.runtime.direct_c_array(array_type, \
                        array_shape, array_handle)
                self._arrays[array_hash] = this_laplace_beltrami2_times_n
            return this_laplace_beltrami2_times_n
        
        @this_laplace_beltrami2_times_n.setter
        def this_laplace_beltrami2_times_n(self, this_laplace_beltrami2_times_n):
            self.this_laplace_beltrami2_times_n[...] = this_laplace_beltrami2_times_n
        
        @property
        def lapack_work(self):
            """
            Element lapack_work ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                184
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__lapack_work(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            lapack_work = self._arrays.get(array_hash)
            if lapack_work is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if lapack_work.ctypes.data != array_handle:
                    lapack_work = None
            if lapack_work is None:
                try:
                    lapack_work = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__lapack_work)
                except TypeError:
                    lapack_work = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = lapack_work
            return lapack_work
        
        @lapack_work.setter
        def lapack_work(self, lapack_work):
            self.lapack_work[...] = lapack_work
        
        @property
        def lapack_ipiv(self):
            """
            Element lapack_ipiv ftype=integer pytype=int array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                185
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__lapack_ipiv(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            lapack_ipiv = self._arrays.get(array_hash)
            if lapack_ipiv is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if lapack_ipiv.ctypes.data != array_handle:
                    lapack_ipiv = None
            if lapack_ipiv is None:
                try:
                    lapack_ipiv = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__lapack_ipiv)
                except TypeError:
                    lapack_ipiv = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = lapack_ipiv
            return lapack_ipiv
        
        @lapack_ipiv.setter
        def lapack_ipiv(self, lapack_ipiv):
            self.lapack_ipiv[...] = lapack_ipiv
        
        @property
        def l_p_norm_with_area(self):
            """
            Element l_p_norm_with_area ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                186
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__l_p_norm_with_area(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            l_p_norm_with_area = self._arrays.get(array_hash)
            if l_p_norm_with_area is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if l_p_norm_with_area.ctypes.data != array_handle:
                    l_p_norm_with_area = None
            if l_p_norm_with_area is None:
                try:
                    l_p_norm_with_area = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__l_p_norm_with_area)
                except TypeError:
                    l_p_norm_with_area = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = l_p_norm_with_area
            return l_p_norm_with_area
        
        @l_p_norm_with_area.setter
        def l_p_norm_with_area(self, l_p_norm_with_area):
            self.l_p_norm_with_area[...] = l_p_norm_with_area
        
        @property
        def drmskdomega(self):
            """
            Element drmskdomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                187
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__drmskdomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            drmskdomega = self._arrays.get(array_hash)
            if drmskdomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if drmskdomega.ctypes.data != array_handle:
                    drmskdomega = None
            if drmskdomega is None:
                try:
                    drmskdomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__drmskdomega)
                except TypeError:
                    drmskdomega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = drmskdomega
            return drmskdomega
        
        @drmskdomega.setter
        def drmskdomega(self, drmskdomega):
            self.drmskdomega[...] = drmskdomega
        
        @property
        def darea_coildomega(self):
            """
            Element darea_coildomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                188
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__darea_coildomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            darea_coildomega = self._arrays.get(array_hash)
            if darea_coildomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if darea_coildomega.ctypes.data != array_handle:
                    darea_coildomega = None
            if darea_coildomega is None:
                try:
                    darea_coildomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__darea_coildomega)
                except TypeError:
                    darea_coildomega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = darea_coildomega
            return darea_coildomega
        
        @darea_coildomega.setter
        def darea_coildomega(self, darea_coildomega):
            self.darea_coildomega[...] = darea_coildomega
        
        @property
        def omega_coil(self):
            """
            Element omega_coil ftype=integer pytype=int array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                189
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__omega_coil(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            omega_coil = self._arrays.get(array_hash)
            if omega_coil is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if omega_coil.ctypes.data != array_handle:
                    omega_coil = None
            if omega_coil is None:
                try:
                    omega_coil = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__omega_coil)
                except TypeError:
                    omega_coil = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = omega_coil
            return omega_coil
        
        @omega_coil.setter
        def omega_coil(self, omega_coil):
            self.omega_coil[...] = omega_coil
        
        @property
        def xm_sensitivity(self):
            """
            Element xm_sensitivity ftype=integer pytype=int array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                190
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__xm_sensitivity(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            xm_sensitivity = self._arrays.get(array_hash)
            if xm_sensitivity is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if xm_sensitivity.ctypes.data != array_handle:
                    xm_sensitivity = None
            if xm_sensitivity is None:
                try:
                    xm_sensitivity = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__xm_sensitivity)
                except TypeError:
                    xm_sensitivity = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = xm_sensitivity
            return xm_sensitivity
        
        @xm_sensitivity.setter
        def xm_sensitivity(self, xm_sensitivity):
            self.xm_sensitivity[...] = xm_sensitivity
        
        @property
        def xn_sensitivity(self):
            """
            Element xn_sensitivity ftype=integer pytype=int array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                191
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__xn_sensitivity(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            xn_sensitivity = self._arrays.get(array_hash)
            if xn_sensitivity is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if xn_sensitivity.ctypes.data != array_handle:
                    xn_sensitivity = None
            if xn_sensitivity is None:
                try:
                    xn_sensitivity = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__xn_sensitivity)
                except TypeError:
                    xn_sensitivity = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = xn_sensitivity
            return xn_sensitivity
        
        @xn_sensitivity.setter
        def xn_sensitivity(self, xn_sensitivity):
            self.xn_sensitivity[...] = xn_sensitivity
        
        @property
        def dchi2bdphi(self):
            """
            Element dchi2bdphi ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                192
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dchi2bdphi(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dchi2bdphi = self._arrays.get(array_hash)
            if dchi2bdphi is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dchi2bdphi.ctypes.data != array_handle:
                    dchi2bdphi = None
            if dchi2bdphi is None:
                try:
                    dchi2bdphi = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dchi2bdphi)
                except TypeError:
                    dchi2bdphi = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = dchi2bdphi
            return dchi2bdphi
        
        @dchi2bdphi.setter
        def dchi2bdphi(self, dchi2bdphi):
            self.dchi2bdphi[...] = dchi2bdphi
        
        @property
        def dddomega(self):
            """
            Element dddomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                193
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dddomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dddomega = self._arrays.get(array_hash)
            if dddomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dddomega.ctypes.data != array_handle:
                    dddomega = None
            if dddomega is None:
                try:
                    dddomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dddomega)
                except TypeError:
                    dddomega = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = dddomega
            return dddomega
        
        @dddomega.setter
        def dddomega(self, dddomega):
            self.dddomega[...] = dddomega
        
        @property
        def dfxdomega(self):
            """
            Element dfxdomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                194
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dfxdomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dfxdomega = self._arrays.get(array_hash)
            if dfxdomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dfxdomega.ctypes.data != array_handle:
                    dfxdomega = None
            if dfxdomega is None:
                try:
                    dfxdomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dfxdomega)
                except TypeError:
                    dfxdomega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = dfxdomega
            return dfxdomega
        
        @dfxdomega.setter
        def dfxdomega(self, dfxdomega):
            self.dfxdomega[...] = dfxdomega
        
        @property
        def dfydomega(self):
            """
            Element dfydomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                195
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dfydomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dfydomega = self._arrays.get(array_hash)
            if dfydomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dfydomega.ctypes.data != array_handle:
                    dfydomega = None
            if dfydomega is None:
                try:
                    dfydomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dfydomega)
                except TypeError:
                    dfydomega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = dfydomega
            return dfydomega
        
        @dfydomega.setter
        def dfydomega(self, dfydomega):
            self.dfydomega[...] = dfydomega
        
        @property
        def dfzdomega(self):
            """
            Element dfzdomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                196
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dfzdomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dfzdomega = self._arrays.get(array_hash)
            if dfzdomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dfzdomega.ctypes.data != array_handle:
                    dfzdomega = None
            if dfzdomega is None:
                try:
                    dfzdomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dfzdomega)
                except TypeError:
                    dfzdomega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = dfzdomega
            return dfzdomega
        
        @dfzdomega.setter
        def dfzdomega(self, dfzdomega):
            self.dfzdomega[...] = dfzdomega
        
        @property
        def dnorm_normaldomega(self):
            """
            Element dnorm_normaldomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                197
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dnorm_normaldomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dnorm_normaldomega = self._arrays.get(array_hash)
            if dnorm_normaldomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dnorm_normaldomega.ctypes.data != array_handle:
                    dnorm_normaldomega = None
            if dnorm_normaldomega is None:
                try:
                    dnorm_normaldomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dnorm_normaldomega)
                except TypeError:
                    dnorm_normaldomega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = dnorm_normaldomega
            return dnorm_normaldomega
        
        @dnorm_normaldomega.setter
        def dnorm_normaldomega(self, dnorm_normaldomega):
            self.dnorm_normaldomega[...] = dnorm_normaldomega
        
        @property
        def dgdomega(self):
            """
            Element dgdomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                198
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dgdomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dgdomega = self._arrays.get(array_hash)
            if dgdomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dgdomega.ctypes.data != array_handle:
                    dgdomega = None
            if dgdomega is None:
                try:
                    dgdomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dgdomega)
                except TypeError:
                    dgdomega = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = dgdomega
            return dgdomega
        
        @dgdomega.setter
        def dgdomega(self, dgdomega):
            self.dgdomega[...] = dgdomega
        
        @property
        def dnormxdomega(self):
            """
            Element dnormxdomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                199
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dnormxdomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dnormxdomega = self._arrays.get(array_hash)
            if dnormxdomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dnormxdomega.ctypes.data != array_handle:
                    dnormxdomega = None
            if dnormxdomega is None:
                try:
                    dnormxdomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dnormxdomega)
                except TypeError:
                    dnormxdomega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = dnormxdomega
            return dnormxdomega
        
        @dnormxdomega.setter
        def dnormxdomega(self, dnormxdomega):
            self.dnormxdomega[...] = dnormxdomega
        
        @property
        def dnormydomega(self):
            """
            Element dnormydomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                200
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dnormydomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dnormydomega = self._arrays.get(array_hash)
            if dnormydomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dnormydomega.ctypes.data != array_handle:
                    dnormydomega = None
            if dnormydomega is None:
                try:
                    dnormydomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dnormydomega)
                except TypeError:
                    dnormydomega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = dnormydomega
            return dnormydomega
        
        @dnormydomega.setter
        def dnormydomega(self, dnormydomega):
            self.dnormydomega[...] = dnormydomega
        
        @property
        def dnormzdomega(self):
            """
            Element dnormzdomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                201
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dnormzdomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dnormzdomega = self._arrays.get(array_hash)
            if dnormzdomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dnormzdomega.ctypes.data != array_handle:
                    dnormzdomega = None
            if dnormzdomega is None:
                try:
                    dnormzdomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dnormzdomega)
                except TypeError:
                    dnormzdomega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = dnormzdomega
            return dnormzdomega
        
        @dnormzdomega.setter
        def dnormzdomega(self, dnormzdomega):
            self.dnormzdomega[...] = dnormzdomega
        
        @property
        def dchi2domega(self):
            """
            Element dchi2domega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                202
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dchi2domega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dchi2domega = self._arrays.get(array_hash)
            if dchi2domega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dchi2domega.ctypes.data != array_handle:
                    dchi2domega = None
            if dchi2domega is None:
                try:
                    dchi2domega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dchi2domega)
                except TypeError:
                    dchi2domega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = dchi2domega
            return dchi2domega
        
        @dchi2domega.setter
        def dchi2domega(self, dchi2domega):
            self.dchi2domega[...] = dchi2domega
        
        @property
        def dchi2kdomega(self):
            """
            Element dchi2kdomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                203
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dchi2kdomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dchi2kdomega = self._arrays.get(array_hash)
            if dchi2kdomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dchi2kdomega.ctypes.data != array_handle:
                    dchi2kdomega = None
            if dchi2kdomega is None:
                try:
                    dchi2kdomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dchi2kdomega)
                except TypeError:
                    dchi2kdomega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = dchi2kdomega
            return dchi2kdomega
        
        @dchi2kdomega.setter
        def dchi2kdomega(self, dchi2kdomega):
            self.dchi2kdomega[...] = dchi2kdomega
        
        @property
        def dchi2bdomega(self):
            """
            Element dchi2bdomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                204
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dchi2bdomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dchi2bdomega = self._arrays.get(array_hash)
            if dchi2bdomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dchi2bdomega.ctypes.data != array_handle:
                    dchi2bdomega = None
            if dchi2bdomega is None:
                try:
                    dchi2bdomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dchi2bdomega)
                except TypeError:
                    dchi2bdomega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = dchi2bdomega
            return dchi2bdomega
        
        @dchi2bdomega.setter
        def dchi2bdomega(self, dchi2bdomega):
            self.dchi2bdomega[...] = dchi2bdomega
        
        @property
        def dchi2kdomega_withoutadjoint(self):
            """
            Element dchi2kdomega_withoutadjoint ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                205
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dchi2kdomega_withoutadjoint(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dchi2kdomega_withoutadjoint = self._arrays.get(array_hash)
            if dchi2kdomega_withoutadjoint is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dchi2kdomega_withoutadjoint.ctypes.data != array_handle:
                    dchi2kdomega_withoutadjoint = None
            if dchi2kdomega_withoutadjoint is None:
                try:
                    dchi2kdomega_withoutadjoint = \
                        f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dchi2kdomega_withoutadjoint)
                except TypeError:
                    dchi2kdomega_withoutadjoint = f90wrap.runtime.direct_c_array(array_type, \
                        array_shape, array_handle)
                self._arrays[array_hash] = dchi2kdomega_withoutadjoint
            return dchi2kdomega_withoutadjoint
        
        @dchi2kdomega_withoutadjoint.setter
        def dchi2kdomega_withoutadjoint(self, dchi2kdomega_withoutadjoint):
            self.dchi2kdomega_withoutadjoint[...] = dchi2kdomega_withoutadjoint
        
        @property
        def dchi2bdomega_withoutadjoint(self):
            """
            Element dchi2bdomega_withoutadjoint ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                206
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dchi2bdomega_withoutadjoint(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dchi2bdomega_withoutadjoint = self._arrays.get(array_hash)
            if dchi2bdomega_withoutadjoint is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dchi2bdomega_withoutadjoint.ctypes.data != array_handle:
                    dchi2bdomega_withoutadjoint = None
            if dchi2bdomega_withoutadjoint is None:
                try:
                    dchi2bdomega_withoutadjoint = \
                        f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dchi2bdomega_withoutadjoint)
                except TypeError:
                    dchi2bdomega_withoutadjoint = f90wrap.runtime.direct_c_array(array_type, \
                        array_shape, array_handle)
                self._arrays[array_hash] = dchi2bdomega_withoutadjoint
            return dchi2bdomega_withoutadjoint
        
        @dchi2bdomega_withoutadjoint.setter
        def dchi2bdomega_withoutadjoint(self, dchi2bdomega_withoutadjoint):
            self.dchi2bdomega_withoutadjoint[...] = dchi2bdomega_withoutadjoint
        
        @property
        def drdomega(self):
            """
            Element drdomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                207
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__drdomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            drdomega = self._arrays.get(array_hash)
            if drdomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if drdomega.ctypes.data != array_handle:
                    drdomega = None
            if drdomega is None:
                try:
                    drdomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__drdomega)
                except TypeError:
                    drdomega = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = drdomega
            return drdomega
        
        @drdomega.setter
        def drdomega(self, drdomega):
            self.drdomega[...] = drdomega
        
        @property
        def domegadxdtheta(self):
            """
            Element domegadxdtheta ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                208
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__domegadxdtheta(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            domegadxdtheta = self._arrays.get(array_hash)
            if domegadxdtheta is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if domegadxdtheta.ctypes.data != array_handle:
                    domegadxdtheta = None
            if domegadxdtheta is None:
                try:
                    domegadxdtheta = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__domegadxdtheta)
                except TypeError:
                    domegadxdtheta = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = domegadxdtheta
            return domegadxdtheta
        
        @domegadxdtheta.setter
        def domegadxdtheta(self, domegadxdtheta):
            self.domegadxdtheta[...] = domegadxdtheta
        
        @property
        def domegadxdzeta(self):
            """
            Element domegadxdzeta ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                209
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__domegadxdzeta(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            domegadxdzeta = self._arrays.get(array_hash)
            if domegadxdzeta is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if domegadxdzeta.ctypes.data != array_handle:
                    domegadxdzeta = None
            if domegadxdzeta is None:
                try:
                    domegadxdzeta = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__domegadxdzeta)
                except TypeError:
                    domegadxdzeta = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = domegadxdzeta
            return domegadxdzeta
        
        @domegadxdzeta.setter
        def domegadxdzeta(self, domegadxdzeta):
            self.domegadxdzeta[...] = domegadxdzeta
        
        @property
        def domegadydtheta(self):
            """
            Element domegadydtheta ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                210
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__domegadydtheta(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            domegadydtheta = self._arrays.get(array_hash)
            if domegadydtheta is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if domegadydtheta.ctypes.data != array_handle:
                    domegadydtheta = None
            if domegadydtheta is None:
                try:
                    domegadydtheta = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__domegadydtheta)
                except TypeError:
                    domegadydtheta = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = domegadydtheta
            return domegadydtheta
        
        @domegadydtheta.setter
        def domegadydtheta(self, domegadydtheta):
            self.domegadydtheta[...] = domegadydtheta
        
        @property
        def domegadydzeta(self):
            """
            Element domegadydzeta ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                211
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__domegadydzeta(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            domegadydzeta = self._arrays.get(array_hash)
            if domegadydzeta is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if domegadydzeta.ctypes.data != array_handle:
                    domegadydzeta = None
            if domegadydzeta is None:
                try:
                    domegadydzeta = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__domegadydzeta)
                except TypeError:
                    domegadydzeta = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = domegadydzeta
            return domegadydzeta
        
        @domegadydzeta.setter
        def domegadydzeta(self, domegadydzeta):
            self.domegadydzeta[...] = domegadydzeta
        
        @property
        def domegadzdtheta(self):
            """
            Element domegadzdtheta ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                212
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__domegadzdtheta(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            domegadzdtheta = self._arrays.get(array_hash)
            if domegadzdtheta is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if domegadzdtheta.ctypes.data != array_handle:
                    domegadzdtheta = None
            if domegadzdtheta is None:
                try:
                    domegadzdtheta = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__domegadzdtheta)
                except TypeError:
                    domegadzdtheta = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = domegadzdtheta
            return domegadzdtheta
        
        @domegadzdtheta.setter
        def domegadzdtheta(self, domegadzdtheta):
            self.domegadzdtheta[...] = domegadzdtheta
        
        @property
        def domegadzdzeta(self):
            """
            Element domegadzdzeta ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                213
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__domegadzdzeta(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            domegadzdzeta = self._arrays.get(array_hash)
            if domegadzdzeta is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if domegadzdzeta.ctypes.data != array_handle:
                    domegadzdzeta = None
            if domegadzdzeta is None:
                try:
                    domegadzdzeta = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__domegadzdzeta)
                except TypeError:
                    domegadzdzeta = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = domegadzdzeta
            return domegadzdzeta
        
        @domegadzdzeta.setter
        def domegadzdzeta(self, domegadzdzeta):
            self.domegadzdzeta[...] = domegadzdzeta
        
        @property
        def dhdomega(self):
            """
            Element dhdomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                214
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dhdomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dhdomega = self._arrays.get(array_hash)
            if dhdomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dhdomega.ctypes.data != array_handle:
                    dhdomega = None
            if dhdomega is None:
                try:
                    dhdomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dhdomega)
                except TypeError:
                    dhdomega = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = dhdomega
            return dhdomega
        
        @dhdomega.setter
        def dhdomega(self, dhdomega):
            self.dhdomega[...] = dhdomega
        
        @property
        def domegadx(self):
            """
            Element domegadx ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                215
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__domegadx(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            domegadx = self._arrays.get(array_hash)
            if domegadx is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if domegadx.ctypes.data != array_handle:
                    domegadx = None
            if domegadx is None:
                try:
                    domegadx = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__domegadx)
                except TypeError:
                    domegadx = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = domegadx
            return domegadx
        
        @domegadx.setter
        def domegadx(self, domegadx):
            self.domegadx[...] = domegadx
        
        @property
        def domegady(self):
            """
            Element domegady ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                216
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__domegady(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            domegady = self._arrays.get(array_hash)
            if domegady is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if domegady.ctypes.data != array_handle:
                    domegady = None
            if domegady is None:
                try:
                    domegady = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__domegady)
                except TypeError:
                    domegady = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = domegady
            return domegady
        
        @domegady.setter
        def domegady(self, domegady):
            self.domegady[...] = domegady
        
        @property
        def domegadz(self):
            """
            Element domegadz ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                217
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__domegadz(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            domegadz = self._arrays.get(array_hash)
            if domegadz is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if domegadz.ctypes.data != array_handle:
                    domegadz = None
            if domegadz is None:
                try:
                    domegadz = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__domegadz)
                except TypeError:
                    domegadz = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = domegadz
            return domegadz
        
        @domegadz.setter
        def domegadz(self, domegadz):
            self.domegadz[...] = domegadz
        
        @property
        def q_k(self):
            """
            Element q_k ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                218
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__q_k(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            q_k = self._arrays.get(array_hash)
            if q_k is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if q_k.ctypes.data != array_handle:
                    q_k = None
            if q_k is None:
                try:
                    q_k = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__q_k)
                except TypeError:
                    q_k = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = q_k
            return q_k
        
        @q_k.setter
        def q_k(self, q_k):
            self.q_k[...] = q_k
        
        @property
        def q_b(self):
            """
            Element q_b ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                219
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__q_b(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            q_b = self._arrays.get(array_hash)
            if q_b is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if q_b.ctypes.data != array_handle:
                    q_b = None
            if q_b is None:
                try:
                    q_b = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__q_b)
                except TypeError:
                    q_b = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = q_b
            return q_b
        
        @q_b.setter
        def q_b(self, q_b):
            self.q_b[...] = q_b
        
        @property
        def dfdomega(self):
            """
            Element dfdomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                220
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dfdomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dfdomega = self._arrays.get(array_hash)
            if dfdomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dfdomega.ctypes.data != array_handle:
                    dfdomega = None
            if dfdomega is None:
                try:
                    dfdomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dfdomega)
                except TypeError:
                    dfdomega = f90wrap.runtime.direct_c_array(array_type, array_shape, array_handle)
                self._arrays[array_hash] = dfdomega
            return dfdomega
        
        @dfdomega.setter
        def dfdomega(self, dfdomega):
            self.dfdomega[...] = dfdomega
        
        @property
        def drhs_bdomega(self):
            """
            Element drhs_bdomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                221
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__drhs_bdomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            drhs_bdomega = self._arrays.get(array_hash)
            if drhs_bdomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if drhs_bdomega.ctypes.data != array_handle:
                    drhs_bdomega = None
            if drhs_bdomega is None:
                try:
                    drhs_bdomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__drhs_bdomega)
                except TypeError:
                    drhs_bdomega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = drhs_bdomega
            return drhs_bdomega
        
        @drhs_bdomega.setter
        def drhs_bdomega(self, drhs_bdomega):
            self.drhs_bdomega[...] = drhs_bdomega
        
        @property
        def drhs_kdomega(self):
            """
            Element drhs_kdomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                222
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__drhs_kdomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            drhs_kdomega = self._arrays.get(array_hash)
            if drhs_kdomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if drhs_kdomega.ctypes.data != array_handle:
                    drhs_kdomega = None
            if drhs_kdomega is None:
                try:
                    drhs_kdomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__drhs_kdomega)
                except TypeError:
                    drhs_kdomega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = drhs_kdomega
            return drhs_kdomega
        
        @drhs_kdomega.setter
        def drhs_kdomega(self, drhs_kdomega):
            self.drhs_kdomega[...] = drhs_kdomega
        
        @property
        def dmatrix_kdomega(self):
            """
            Element dmatrix_kdomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                223
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dmatrix_kdomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dmatrix_kdomega = self._arrays.get(array_hash)
            if dmatrix_kdomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dmatrix_kdomega.ctypes.data != array_handle:
                    dmatrix_kdomega = None
            if dmatrix_kdomega is None:
                try:
                    dmatrix_kdomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dmatrix_kdomega)
                except TypeError:
                    dmatrix_kdomega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = dmatrix_kdomega
            return dmatrix_kdomega
        
        @dmatrix_kdomega.setter
        def dmatrix_kdomega(self, dmatrix_kdomega):
            self.dmatrix_kdomega[...] = dmatrix_kdomega
        
        @property
        def dmatrix_bdomega(self):
            """
            Element dmatrix_bdomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                224
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dmatrix_bdomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dmatrix_bdomega = self._arrays.get(array_hash)
            if dmatrix_bdomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dmatrix_bdomega.ctypes.data != array_handle:
                    dmatrix_bdomega = None
            if dmatrix_bdomega is None:
                try:
                    dmatrix_bdomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dmatrix_bdomega)
                except TypeError:
                    dmatrix_bdomega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = dmatrix_bdomega
            return dmatrix_bdomega
        
        @dmatrix_bdomega.setter
        def dmatrix_bdomega(self, dmatrix_bdomega):
            self.dmatrix_bdomega[...] = dmatrix_bdomega
        
        @property
        def dvolume_coildomega(self):
            """
            Element dvolume_coildomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                225
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dvolume_coildomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dvolume_coildomega = self._arrays.get(array_hash)
            if dvolume_coildomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dvolume_coildomega.ctypes.data != array_handle:
                    dvolume_coildomega = None
            if dvolume_coildomega is None:
                try:
                    dvolume_coildomega = f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dvolume_coildomega)
                except TypeError:
                    dvolume_coildomega = f90wrap.runtime.direct_c_array(array_type, array_shape, \
                        array_handle)
                self._arrays[array_hash] = dvolume_coildomega
            return dvolume_coildomega
        
        @dvolume_coildomega.setter
        def dvolume_coildomega(self, dvolume_coildomega):
            self.dvolume_coildomega[...] = dvolume_coildomega
        
        @property
        def dcoil_plasma_dist_mindomega(self):
            """
            Element dcoil_plasma_dist_mindomega ftype=real(dp) pytype=float array
            Defined at \
                /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 line \
                226
            """
            array_ndim, array_type, array_shape, array_handle = \
                _regcoil_f90wrap.f90wrap_regcoil_context__array__dcoil_plasma_dist_mindomega(self._handle)
            array_hash = hash((array_ndim, array_type, tuple(array_shape), array_handle))
            dcoil_plasma_dist_mindomega = self._arrays.get(array_hash)
            if dcoil_plasma_dist_mindomega is not None:
                # Validate cached array: check data pointer matches current handle (issue #222)
                # Arrays can be deallocated and reallocated at same address, invalidating cache
                if dcoil_plasma_dist_mindomega.ctypes.data != array_handle:
                    dcoil_plasma_dist_mindomega = None
            if dcoil_plasma_dist_mindomega is None:
                try:
                    dcoil_plasma_dist_mindomega = \
                        f90wrap.runtime.get_array(f90wrap.runtime.sizeof_fortran_t,
                                            self._handle,
                                            _regcoil_f90wrap.f90wrap_regcoil_context__array__dcoil_plasma_dist_mindomega)
                except TypeError:
                    dcoil_plasma_dist_mindomega = f90wrap.runtime.direct_c_array(array_type, \
                        array_shape, array_handle)
                self._arrays[array_hash] = dcoil_plasma_dist_mindomega
            return dcoil_plasma_dist_mindomega
        
        @dcoil_plasma_dist_mindomega.setter
        def dcoil_plasma_dist_mindomega(self, dcoil_plasma_dist_mindomega):
            self.dcoil_plasma_dist_mindomega[...] = dcoil_plasma_dist_mindomega
        
        def __str__(self):
            ret = ['<regcoil_context>{\n']
            ret.append('    general_option : ')
            ret.append(repr(self.general_option))
            ret.append(',\n    verbose : ')
            ret.append(repr(self.verbose))
            ret.append(',\n    omp_num_threads : ')
            ret.append(repr(self.omp_num_threads))
            ret.append(',\n    regularization_term_option : ')
            ret.append(repr(self.regularization_term_option))
            ret.append(',\n    ntheta_plasma : ')
            ret.append(repr(self.ntheta_plasma))
            ret.append(',\n    nzeta_plasma : ')
            ret.append(repr(self.nzeta_plasma))
            ret.append(',\n    nzetal_plasma : ')
            ret.append(repr(self.nzetal_plasma))
            ret.append(',\n    ntheta_coil : ')
            ret.append(repr(self.ntheta_coil))
            ret.append(',\n    nzeta_coil : ')
            ret.append(repr(self.nzeta_coil))
            ret.append(',\n    nzetal_coil : ')
            ret.append(repr(self.nzetal_coil))
            ret.append(',\n    geometry_option_plasma : ')
            ret.append(repr(self.geometry_option_plasma))
            ret.append(',\n    geometry_option_coil : ')
            ret.append(repr(self.geometry_option_coil))
            ret.append(',\n    r0_plasma : ')
            ret.append(repr(self.r0_plasma))
            ret.append(',\n    r0_coil : ')
            ret.append(repr(self.r0_coil))
            ret.append(',\n    a_plasma : ')
            ret.append(repr(self.a_plasma))
            ret.append(',\n    a_coil : ')
            ret.append(repr(self.a_coil))
            ret.append(',\n    separation : ')
            ret.append(repr(self.separation))
            ret.append(',\n    wout_filename : ')
            ret.append(repr(self.wout_filename))
            ret.append(',\n    shape_filename_plasma : ')
            ret.append(repr(self.shape_filename_plasma))
            ret.append(',\n    nescin_filename : ')
            ret.append(repr(self.nescin_filename))
            ret.append(',\n    nescout_filename : ')
            ret.append(repr(self.nescout_filename))
            ret.append(',\n    efit_filename : ')
            ret.append(repr(self.efit_filename))
            ret.append(',\n    output_filename : ')
            ret.append(repr(self.output_filename))
            ret.append(',\n    dtheta_plasma : ')
            ret.append(repr(self.dtheta_plasma))
            ret.append(',\n    dzeta_plasma : ')
            ret.append(repr(self.dzeta_plasma))
            ret.append(',\n    dtheta_coil : ')
            ret.append(repr(self.dtheta_coil))
            ret.append(',\n    dzeta_coil : ')
            ret.append(repr(self.dzeta_coil))
            ret.append(',\n    mpol_potential : ')
            ret.append(repr(self.mpol_potential))
            ret.append(',\n    ntor_potential : ')
            ret.append(repr(self.ntor_potential))
            ret.append(',\n    mnmax_plasma : ')
            ret.append(repr(self.mnmax_plasma))
            ret.append(',\n    mnmax_coil : ')
            ret.append(repr(self.mnmax_coil))
            ret.append(',\n    mnmax_potential : ')
            ret.append(repr(self.mnmax_potential))
            ret.append(',\n    num_basis_functions : ')
            ret.append(repr(self.num_basis_functions))
            ret.append(',\n    nfp : ')
            ret.append(repr(self.nfp))
            ret.append(',\n    lasym : ')
            ret.append(repr(self.lasym))
            ret.append(',\n    max_mpol_coil : ')
            ret.append(repr(self.max_mpol_coil))
            ret.append(',\n    max_ntor_coil : ')
            ret.append(repr(self.max_ntor_coil))
            ret.append(',\n    mpol_coil_filter : ')
            ret.append(repr(self.mpol_coil_filter))
            ret.append(',\n    ntor_coil_filter : ')
            ret.append(repr(self.ntor_coil_filter))
            ret.append(',\n    save_level : ')
            ret.append(repr(self.save_level))
            ret.append(',\n    nfp_imposed : ')
            ret.append(repr(self.nfp_imposed))
            ret.append(',\n    symmetry_option : ')
            ret.append(repr(self.symmetry_option))
            ret.append(',\n    total_time : ')
            ret.append(repr(self.total_time))
            ret.append(',\n    efit_num_modes : ')
            ret.append(repr(self.efit_num_modes))
            ret.append(',\n    efit_psin : ')
            ret.append(repr(self.efit_psin))
            ret.append(',\n    constant_arclength_tolerance : ')
            ret.append(repr(self.constant_arclength_tolerance))
            ret.append(',\n    mpol_transform_refinement : ')
            ret.append(repr(self.mpol_transform_refinement))
            ret.append(',\n    ntor_transform_refinement : ')
            ret.append(repr(self.ntor_transform_refinement))
            ret.append(',\n    area_plasma : ')
            ret.append(repr(self.area_plasma))
            ret.append(',\n    area_coil : ')
            ret.append(repr(self.area_coil))
            ret.append(',\n    volume_plasma : ')
            ret.append(repr(self.volume_plasma))
            ret.append(',\n    volume_coil : ')
            ret.append(repr(self.volume_coil))
            ret.append(',\n    net_poloidal_current_amperes : ')
            ret.append(repr(self.net_poloidal_current_amperes))
            ret.append(',\n    net_toroidal_current_amperes : ')
            ret.append(repr(self.net_toroidal_current_amperes))
            ret.append(',\n    load_bnorm : ')
            ret.append(repr(self.load_bnorm))
            ret.append(',\n    bnorm_filename : ')
            ret.append(repr(self.bnorm_filename))
            ret.append(',\n    curpol : ')
            ret.append(repr(self.curpol))
            ret.append(',\n    nbf : ')
            ret.append(repr(self.nbf))
            ret.append(',\n    nlambda : ')
            ret.append(repr(self.nlambda))
            ret.append(',\n    lambda_min : ')
            ret.append(repr(self.lambda_min))
            ret.append(',\n    lambda_max : ')
            ret.append(repr(self.lambda_max))
            ret.append(',\n    lapack_info : ')
            ret.append(repr(self.lapack_info))
            ret.append(',\n    lapack_lwork : ')
            ret.append(repr(self.lapack_lwork))
            ret.append(',\n    target_value : ')
            ret.append(repr(self.target_value))
            ret.append(',\n    lambda_search_tolerance : ')
            ret.append(repr(self.lambda_search_tolerance))
            ret.append(',\n    exit_code : ')
            ret.append(repr(self.exit_code))
            ret.append(',\n    chi2_b_target : ')
            ret.append(repr(self.chi2_b_target))
            ret.append(',\n    fixed_norm_sensitivity_option : ')
            ret.append(repr(self.fixed_norm_sensitivity_option))
            ret.append(',\n    sensitivity_option : ')
            ret.append(repr(self.sensitivity_option))
            ret.append(',\n    sensitivity_symmetry_option : ')
            ret.append(repr(self.sensitivity_symmetry_option))
            ret.append(',\n    nmax_sensitivity : ')
            ret.append(repr(self.nmax_sensitivity))
            ret.append(',\n    mmax_sensitivity : ')
            ret.append(repr(self.mmax_sensitivity))
            ret.append(',\n    target_option_p : ')
            ret.append(repr(self.target_option_p))
            ret.append(',\n    coil_plasma_dist_lse_p : ')
            ret.append(repr(self.coil_plasma_dist_lse_p))
            ret.append(',\n    mnmax_sensitivity : ')
            ret.append(repr(self.mnmax_sensitivity))
            ret.append(',\n    nomega_coil : ')
            ret.append(repr(self.nomega_coil))
            ret.append(',\n    coil_plasma_dist_min : ')
            ret.append(repr(self.coil_plasma_dist_min))
            ret.append(',\n    coil_plasma_dist_max : ')
            ret.append(repr(self.coil_plasma_dist_max))
            ret.append(',\n    coil_plasma_dist_min_lse : ')
            ret.append(repr(self.coil_plasma_dist_min_lse))
            ret.append(',\n    coil_plasma_dist_max_lse : ')
            ret.append(repr(self.coil_plasma_dist_max_lse))
            ret.append(',\n    target_option : ')
            ret.append(repr(self.target_option))
            ret.append(',\n    theta_plasma : ')
            ret.append(repr(self.theta_plasma))
            ret.append(',\n    zeta_plasma : ')
            ret.append(repr(self.zeta_plasma))
            ret.append(',\n    zetal_plasma : ')
            ret.append(repr(self.zetal_plasma))
            ret.append(',\n    r_plasma : ')
            ret.append(repr(self.r_plasma))
            ret.append(',\n    drdtheta_plasma : ')
            ret.append(repr(self.drdtheta_plasma))
            ret.append(',\n    drdzeta_plasma : ')
            ret.append(repr(self.drdzeta_plasma))
            ret.append(',\n    normal_plasma : ')
            ret.append(repr(self.normal_plasma))
            ret.append(',\n    g : ')
            ret.append(repr(self.g))
            ret.append(',\n    f_x : ')
            ret.append(repr(self.f_x))
            ret.append(',\n    f_y : ')
            ret.append(repr(self.f_y))
            ret.append(',\n    f_z : ')
            ret.append(repr(self.f_z))
            ret.append(',\n    f_laplace_beltrami : ')
            ret.append(repr(self.f_laplace_beltrami))
            ret.append(',\n    h : ')
            ret.append(repr(self.h))
            ret.append(',\n    d_x : ')
            ret.append(repr(self.d_x))
            ret.append(',\n    d_y : ')
            ret.append(repr(self.d_y))
            ret.append(',\n    d_z : ')
            ret.append(repr(self.d_z))
            ret.append(',\n    d_laplace_beltrami : ')
            ret.append(repr(self.d_laplace_beltrami))
            ret.append(',\n    bnormal_from_plasma_current : ')
            ret.append(repr(self.bnormal_from_plasma_current))
            ret.append(',\n    bnormal_from_net_coil_currents : ')
            ret.append(repr(self.bnormal_from_net_coil_currents))
            ret.append(',\n    matrix_b : ')
            ret.append(repr(self.matrix_b))
            ret.append(',\n    matrix_regularization : ')
            ret.append(repr(self.matrix_regularization))
            ret.append(',\n    inductance : ')
            ret.append(repr(self.inductance))
            ret.append(',\n    single_valued_current_potential_mn : ')
            ret.append(repr(self.single_valued_current_potential_mn))
            ret.append(',\n    single_valued_current_potential_thetazeta : ')
            ret.append(repr(self.single_valued_current_potential_thetazeta))
            ret.append(',\n    current_potential : ')
            ret.append(repr(self.current_potential))
            ret.append(',\n    rhs_b : ')
            ret.append(repr(self.rhs_b))
            ret.append(',\n    rhs_regularization : ')
            ret.append(repr(self.rhs_regularization))
            ret.append(',\n    bnormal_total : ')
            ret.append(repr(self.bnormal_total))
            ret.append(',\n    k2 : ')
            ret.append(repr(self.k2))
            ret.append(',\n    laplace_beltrami2 : ')
            ret.append(repr(self.laplace_beltrami2))
            ret.append(',\n    chi2_b : ')
            ret.append(repr(self.chi2_b))
            ret.append(',\n    chi2_k : ')
            ret.append(repr(self.chi2_k))
            ret.append(',\n    max_bnormal : ')
            ret.append(repr(self.max_bnormal))
            ret.append(',\n    max_k : ')
            ret.append(repr(self.max_k))
            ret.append(',\n    chi2_laplace_beltrami : ')
            ret.append(repr(self.chi2_laplace_beltrami))
            ret.append(',\n    lp_norm_k : ')
            ret.append(repr(self.lp_norm_k))
            ret.append(',\n    max_k_lse : ')
            ret.append(repr(self.max_k_lse))
            ret.append(',\n    theta_coil : ')
            ret.append(repr(self.theta_coil))
            ret.append(',\n    zeta_coil : ')
            ret.append(repr(self.zeta_coil))
            ret.append(',\n    zetal_coil : ')
            ret.append(repr(self.zetal_coil))
            ret.append(',\n    r_coil : ')
            ret.append(repr(self.r_coil))
            ret.append(',\n    drdtheta_coil : ')
            ret.append(repr(self.drdtheta_coil))
            ret.append(',\n    drdzeta_coil : ')
            ret.append(repr(self.drdzeta_coil))
            ret.append(',\n    normal_coil : ')
            ret.append(repr(self.normal_coil))
            ret.append(',\n    d2rdtheta2_coil : ')
            ret.append(repr(self.d2rdtheta2_coil))
            ret.append(',\n    d2rdthetadzeta_coil : ')
            ret.append(repr(self.d2rdthetadzeta_coil))
            ret.append(',\n    d2rdzeta2_coil : ')
            ret.append(repr(self.d2rdzeta2_coil))
            ret.append(',\n    norm_normal_plasma : ')
            ret.append(repr(self.norm_normal_plasma))
            ret.append(',\n    norm_normal_coil : ')
            ret.append(repr(self.norm_normal_coil))
            ret.append(',\n    basis_functions : ')
            ret.append(repr(self.basis_functions))
            ret.append(',\n    xm_plasma : ')
            ret.append(repr(self.xm_plasma))
            ret.append(',\n    xn_plasma : ')
            ret.append(repr(self.xn_plasma))
            ret.append(',\n    xm_coil : ')
            ret.append(repr(self.xm_coil))
            ret.append(',\n    xn_coil : ')
            ret.append(repr(self.xn_coil))
            ret.append(',\n    xm_potential : ')
            ret.append(repr(self.xm_potential))
            ret.append(',\n    xn_potential : ')
            ret.append(repr(self.xn_potential))
            ret.append(',\n    rmns_plasma : ')
            ret.append(repr(self.rmns_plasma))
            ret.append(',\n    zmnc_plasma : ')
            ret.append(repr(self.zmnc_plasma))
            ret.append(',\n    rmnc_plasma : ')
            ret.append(repr(self.rmnc_plasma))
            ret.append(',\n    zmns_plasma : ')
            ret.append(repr(self.zmns_plasma))
            ret.append(',\n    rmns_coil : ')
            ret.append(repr(self.rmns_coil))
            ret.append(',\n    zmnc_coil : ')
            ret.append(repr(self.zmnc_coil))
            ret.append(',\n    rmnc_coil : ')
            ret.append(repr(self.rmnc_coil))
            ret.append(',\n    zmns_coil : ')
            ret.append(repr(self.zmns_coil))
            ret.append(',\n    bfn : ')
            ret.append(repr(self.bfn))
            ret.append(',\n    bfm : ')
            ret.append(repr(self.bfm))
            ret.append(',\n    bfs : ')
            ret.append(repr(self.bfs))
            ret.append(',\n    bfc : ')
            ret.append(repr(self.bfc))
            ret.append(',\n    lambda_ : ')
            ret.append(repr(self.lambda_))
            ret.append(',\n    matrix : ')
            ret.append(repr(self.matrix))
            ret.append(',\n    this_current_potential : ')
            ret.append(repr(self.this_current_potential))
            ret.append(',\n    rhs : ')
            ret.append(repr(self.rhs))
            ret.append(',\n    solution : ')
            ret.append(repr(self.solution))
            ret.append(',\n    kdifference_x : ')
            ret.append(repr(self.kdifference_x))
            ret.append(',\n    kdifference_y : ')
            ret.append(repr(self.kdifference_y))
            ret.append(',\n    kdifference_z : ')
            ret.append(repr(self.kdifference_z))
            ret.append(',\n    kdifference_laplace_beltrami : ')
            ret.append(repr(self.kdifference_laplace_beltrami))
            ret.append(',\n    this_k2_times_n : ')
            ret.append(repr(self.this_k2_times_n))
            ret.append(',\n    this_laplace_beltrami2_times_n : ')
            ret.append(repr(self.this_laplace_beltrami2_times_n))
            ret.append(',\n    lapack_work : ')
            ret.append(repr(self.lapack_work))
            ret.append(',\n    lapack_ipiv : ')
            ret.append(repr(self.lapack_ipiv))
            ret.append(',\n    l_p_norm_with_area : ')
            ret.append(repr(self.l_p_norm_with_area))
            ret.append(',\n    drmskdomega : ')
            ret.append(repr(self.drmskdomega))
            ret.append(',\n    darea_coildomega : ')
            ret.append(repr(self.darea_coildomega))
            ret.append(',\n    omega_coil : ')
            ret.append(repr(self.omega_coil))
            ret.append(',\n    xm_sensitivity : ')
            ret.append(repr(self.xm_sensitivity))
            ret.append(',\n    xn_sensitivity : ')
            ret.append(repr(self.xn_sensitivity))
            ret.append(',\n    dchi2bdphi : ')
            ret.append(repr(self.dchi2bdphi))
            ret.append(',\n    dddomega : ')
            ret.append(repr(self.dddomega))
            ret.append(',\n    dfxdomega : ')
            ret.append(repr(self.dfxdomega))
            ret.append(',\n    dfydomega : ')
            ret.append(repr(self.dfydomega))
            ret.append(',\n    dfzdomega : ')
            ret.append(repr(self.dfzdomega))
            ret.append(',\n    dnorm_normaldomega : ')
            ret.append(repr(self.dnorm_normaldomega))
            ret.append(',\n    dgdomega : ')
            ret.append(repr(self.dgdomega))
            ret.append(',\n    dnormxdomega : ')
            ret.append(repr(self.dnormxdomega))
            ret.append(',\n    dnormydomega : ')
            ret.append(repr(self.dnormydomega))
            ret.append(',\n    dnormzdomega : ')
            ret.append(repr(self.dnormzdomega))
            ret.append(',\n    dchi2domega : ')
            ret.append(repr(self.dchi2domega))
            ret.append(',\n    dchi2kdomega : ')
            ret.append(repr(self.dchi2kdomega))
            ret.append(',\n    dchi2bdomega : ')
            ret.append(repr(self.dchi2bdomega))
            ret.append(',\n    dchi2kdomega_withoutadjoint : ')
            ret.append(repr(self.dchi2kdomega_withoutadjoint))
            ret.append(',\n    dchi2bdomega_withoutadjoint : ')
            ret.append(repr(self.dchi2bdomega_withoutadjoint))
            ret.append(',\n    drdomega : ')
            ret.append(repr(self.drdomega))
            ret.append(',\n    domegadxdtheta : ')
            ret.append(repr(self.domegadxdtheta))
            ret.append(',\n    domegadxdzeta : ')
            ret.append(repr(self.domegadxdzeta))
            ret.append(',\n    domegadydtheta : ')
            ret.append(repr(self.domegadydtheta))
            ret.append(',\n    domegadydzeta : ')
            ret.append(repr(self.domegadydzeta))
            ret.append(',\n    domegadzdtheta : ')
            ret.append(repr(self.domegadzdtheta))
            ret.append(',\n    domegadzdzeta : ')
            ret.append(repr(self.domegadzdzeta))
            ret.append(',\n    dhdomega : ')
            ret.append(repr(self.dhdomega))
            ret.append(',\n    domegadx : ')
            ret.append(repr(self.domegadx))
            ret.append(',\n    domegady : ')
            ret.append(repr(self.domegady))
            ret.append(',\n    domegadz : ')
            ret.append(repr(self.domegadz))
            ret.append(',\n    q_k : ')
            ret.append(repr(self.q_k))
            ret.append(',\n    q_b : ')
            ret.append(repr(self.q_b))
            ret.append(',\n    dfdomega : ')
            ret.append(repr(self.dfdomega))
            ret.append(',\n    drhs_bdomega : ')
            ret.append(repr(self.drhs_bdomega))
            ret.append(',\n    drhs_kdomega : ')
            ret.append(repr(self.drhs_kdomega))
            ret.append(',\n    dmatrix_kdomega : ')
            ret.append(repr(self.dmatrix_kdomega))
            ret.append(',\n    dmatrix_bdomega : ')
            ret.append(repr(self.dmatrix_bdomega))
            ret.append(',\n    dvolume_coildomega : ')
            ret.append(repr(self.dvolume_coildomega))
            ret.append(',\n    dcoil_plasma_dist_mindomega : ')
            ret.append(repr(self.dcoil_plasma_dist_mindomega))
            ret.append('}')
            return ''.join(ret)
        
        _dt_array_initialisers = []
        
    
    @staticmethod
    def regcoil_context_init(self, interface_call=False):
        """
        regcoil_context_init(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 229-231
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_context_init(ctx=self._handle)
    
    @staticmethod
    def regcoil_context_reset(self, interface_call=False):
        """
        regcoil_context_reset(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 233-316
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_context_reset(ctx=self._handle)
    
    @staticmethod
    def regcoil_context_destroy(self, interface_call=False):
        """
        regcoil_context_destroy(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 318-320
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_context_destroy(ctx=self._handle)
    
    @staticmethod
    def regcoil_read_input_file(self, filename, interface_call=False):
        """
        regcoil_read_input_file(self, filename)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 1836-1852
        
        Parameters
        ----------
        ctx : Regcoil_Context
        filename : str
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_read_input_file(ctx=self._handle, \
            filename=filename)
    
    @staticmethod
    def regcoil_set_bnormal(self, bnorm, interface_call=False):
        """
        regcoil_set_bnormal(self, bnorm)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 1854-1862
        
        Parameters
        ----------
        ctx : Regcoil_Context
        bnorm : float array
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_set_bnormal(ctx=self._handle, \
            bnorm=bnorm)
    
    @staticmethod
    def regcoil_set_omp_num_threads(self, nthreads, interface_call=False):
        """
        regcoil_set_omp_num_threads(self, nthreads)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 1864-1870
        
        Parameters
        ----------
        ctx : Regcoil_Context
        nthreads : int32
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_set_omp_num_threads(ctx=self._handle, \
            nthreads=nthreads)
    
    @staticmethod
    def regcoil_set_plasma_fourier(self, xm, xn, rmnc, zmns, rmns, zmnc, nfp_in, \
        lasym_in, interface_call=False):
        """
        regcoil_set_plasma_fourier(self, xm, xn, rmnc, zmns, rmns, zmnc, nfp_in, \
            lasym_in)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 1872-1899
        
        Parameters
        ----------
        ctx : Regcoil_Context
        xm : int array
        xn : int array
        rmnc : float array
        zmns : float array
        rmns : float array
        zmnc : float array
        nfp_in : int32
        lasym_in : bool
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_set_plasma_fourier(ctx=self._handle, \
            xm=xm, xn=xn, rmnc=rmnc, zmns=zmns, rmns=rmns, zmnc=zmnc, nfp_in=nfp_in, \
            lasym_in=lasym_in)
    
    @staticmethod
    def regcoil_set_vmec_wout(self, xm, xn, rmnc_vmec, zmns_vmec, rmns_vmec, \
        zmnc_vmec, ns_vmec, nfp_vmec, lasym_vmec, rmajor_vmec, bvco_vmec, \
        bsubvmnc_vmec, vmec_surface_option, interface_call=False):
        """
        regcoil_set_vmec_wout(self, xm, xn, rmnc_vmec, zmns_vmec, rmns_vmec, zmnc_vmec, \
            ns_vmec, nfp_vmec, lasym_vmec, rmajor_vmec, bvco_vmec, bsubvmnc_vmec, \
            vmec_surface_option)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 1901-1952
        
        Parameters
        ----------
        ctx : Regcoil_Context
        xm : int array
        xn : int array
        rmnc_vmec : float array
        zmns_vmec : float array
        rmns_vmec : float array
        zmnc_vmec : float array
        ns_vmec : int32
        nfp_vmec : int32
        lasym_vmec : bool
        rmajor_vmec : float64
        bvco_vmec : float array
        bsubvmnc_vmec : float array
        vmec_surface_option : int32
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_set_vmec_wout(ctx=self._handle, \
            xm=xm, xn=xn, rmnc_vmec=rmnc_vmec, zmns_vmec=zmns_vmec, rmns_vmec=rmns_vmec, \
            zmnc_vmec=zmnc_vmec, ns_vmec=ns_vmec, nfp_vmec=nfp_vmec, \
            lasym_vmec=lasym_vmec, rmajor_vmec=rmajor_vmec, bvco_vmec=bvco_vmec, \
            bsubvmnc_vmec=bsubvmnc_vmec, vmec_surface_option=vmec_surface_option)
    
    @staticmethod
    def regcoil_set_coil_fourier(self, xm, xn, rmnc, zmns, rmns, zmnc, \
        interface_call=False):
        """
        regcoil_set_coil_fourier(self, xm, xn, rmnc, zmns, rmns, zmnc)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 1954-1976
        
        Parameters
        ----------
        ctx : Regcoil_Context
        xm : int array
        xn : int array
        rmnc : float array
        zmns : float array
        rmns : float array
        zmnc : float array
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_set_coil_fourier(ctx=self._handle, \
            xm=xm, xn=xn, rmnc=rmnc, zmns=zmns, rmns=rmns, zmnc=zmnc)
    
    @staticmethod
    def regcoil_step_validate(self, interface_call=False):
        """
        regcoil_step_validate(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 1978-1982
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_step_validate(ctx=self._handle)
    
    @staticmethod
    def regcoil_step_compute_lambda(self, interface_call=False):
        """
        regcoil_step_compute_lambda(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 1984-1988
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_step_compute_lambda(ctx=self._handle)
    
    @staticmethod
    def regcoil_step_init_plasma(self, interface_call=False):
        """
        regcoil_step_init_plasma(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 1990-1994
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_step_init_plasma(ctx=self._handle)
    
    @staticmethod
    def regcoil_step_init_coil_surface(self, interface_call=False):
        """
        regcoil_step_init_coil_surface(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 1996-2000
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_step_init_coil_surface(ctx=self._handle)
    
    @staticmethod
    def regcoil_step_read_bnorm(self, interface_call=False):
        """
        regcoil_step_read_bnorm(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 2002-2006
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_step_read_bnorm(ctx=self._handle)
    
    @staticmethod
    def regcoil_step_build_matrices(self, interface_call=False):
        """
        regcoil_step_build_matrices(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 2008-2012
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_step_build_matrices(ctx=self._handle)
    
    @staticmethod
    def regcoil_step_prepare_solve(self, interface_call=False):
        """
        regcoil_step_prepare_solve(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 2014-2018
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_step_prepare_solve(ctx=self._handle)
    
    @staticmethod
    def regcoil_step_lambda_scan(self, interface_call=False):
        """
        regcoil_step_lambda_scan(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 2020-2024
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_step_lambda_scan(ctx=self._handle)
    
    @staticmethod
    def regcoil_step_svd_scan(self, interface_call=False):
        """
        regcoil_step_svd_scan(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 2026-2030
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_step_svd_scan(ctx=self._handle)
    
    @staticmethod
    def regcoil_step_auto_regularization_solve(self, interface_call=False):
        """
        regcoil_step_auto_regularization_solve(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 2032-2036
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_step_auto_regularizatioc0fd(ctx=self._handle)
    
    @staticmethod
    def regcoil_step_adjoint_solve(self, interface_call=False):
        """
        regcoil_step_adjoint_solve(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 2038-2042
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_step_adjoint_solve(ctx=self._handle)
    
    @staticmethod
    def regcoil_step_compute_diagnostics_for_nescout_potential(self, \
        interface_call=False):
        """
        regcoil_step_compute_diagnostics_for_nescout_potential(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 2044-2048
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_step_compute_diagnostic6177(ctx=self._handle)
    
    @staticmethod
    def regcoil_step_fixed_norm_sensitivity(self, interface_call=False):
        """
        regcoil_step_fixed_norm_sensitivity(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 2050-2054
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_step_fixed_norm_sensitivity(ctx=self._handle)
    
    @staticmethod
    def regcoil_step_write_output(self, interface_call=False):
        """
        regcoil_step_write_output(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 2056-2060
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_step_write_output(ctx=self._handle)
    
    @staticmethod
    def regcoil_step_solve(self, ilambda, interface_call=False):
        """
        regcoil_step_solve(self, ilambda)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 2062-2067
        
        Parameters
        ----------
        ctx : Regcoil_Context
        ilambda : int32
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_step_solve(ctx=self._handle, \
            ilambda=ilambda)
    
    @staticmethod
    def regcoil_step_diagnostics(self, ilambda, interface_call=False):
        """
        regcoil_step_diagnostics(self, ilambda)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 2069-2074
        
        Parameters
        ----------
        ctx : Regcoil_Context
        ilambda : int32
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_step_diagnostics(ctx=self._handle, \
            ilambda=ilambda)
    
    @staticmethod
    def regcoil_run_all(self, interface_call=False):
        """
        regcoil_run_all(self)
        Defined at \
            /Users/dmcxe/Downloads/regcoil/python/../fortran/regcoil_pywrap_mod.f90 \
            lines 2076-2104
        
        Parameters
        ----------
        ctx : Regcoil_Context
        """
        _regcoil_f90wrap.f90wrap_regcoil_pywrap_mod__regcoil_run_all(ctx=self._handle)
    
    _dt_array_initialisers = []
    
    

regcoil_pywrap_mod = Regcoil_Pywrap_Mod()

