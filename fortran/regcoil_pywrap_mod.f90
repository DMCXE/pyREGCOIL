module regcoil_pywrap_mod
  use stel_kinds, only: dp
  use regcoil_variables
  use regcoil_init_plasma_mod
  use omp_lib, only: omp_set_num_threads
  implicit none
  private
  public :: regcoil_context
  public :: regcoil_context_init, regcoil_context_reset, regcoil_context_destroy
  public :: regcoil_step_validate, regcoil_step_compute_lambda, regcoil_step_init_plasma
  public :: regcoil_step_init_coil_surface, regcoil_step_read_bnorm, regcoil_step_build_matrices
  public :: regcoil_step_prepare_solve, regcoil_step_solve, regcoil_step_diagnostics
  public :: regcoil_step_lambda_scan, regcoil_step_svd_scan, regcoil_step_auto_regularization_solve
  public :: regcoil_step_adjoint_solve, regcoil_step_compute_diagnostics_for_nescout_potential
  public :: regcoil_step_fixed_norm_sensitivity
  public :: regcoil_step_write_output
  public :: regcoil_run_all
  public :: regcoil_read_input_file
  public :: regcoil_set_bnormal
  public :: regcoil_set_plasma_fourier, regcoil_set_coil_fourier
  public :: regcoil_set_vmec_wout
  public :: regcoil_set_omp_num_threads

  type :: regcoil_context
    integer :: general_option
    logical :: verbose
    integer :: omp_num_threads
    character(len=200) :: regularization_term_option
    integer :: ntheta_plasma
    integer :: nzeta_plasma
    integer :: nzetal_plasma
    integer :: ntheta_coil
    integer :: nzeta_coil
    integer :: nzetal_coil
    integer :: geometry_option_plasma
    integer :: geometry_option_coil
    real(dp) :: R0_plasma
    real(dp) :: R0_coil
    real(dp) :: a_plasma
    real(dp) :: a_coil
    real(dp) :: separation
    character(len=200) :: wout_filename
    character(len=200) :: shape_filename_plasma
    character(len=200) :: nescin_filename
    character(len=200) :: nescout_filename
    character(len=200) :: efit_filename
    character(len=200) :: output_filename
    real(dp) :: dtheta_plasma
    real(dp) :: dzeta_plasma
    real(dp) :: dtheta_coil
    real(dp) :: dzeta_coil
    integer :: mpol_potential
    integer :: ntor_potential
    integer :: mnmax_plasma
    integer :: mnmax_coil
    integer :: mnmax_potential
    integer :: num_basis_functions
    integer :: nfp
    logical :: lasym
    integer :: max_mpol_coil
    integer :: max_ntor_coil
    integer :: mpol_coil_filter
    integer :: ntor_coil_filter
    integer :: save_level
    integer :: nfp_imposed
    integer :: symmetry_option
    real(dp) :: total_time
    integer :: efit_num_modes
    real(dp) :: efit_psiN
    real(dp) :: constant_arclength_tolerance
    real(dp) :: mpol_transform_refinement
    real(dp) :: ntor_transform_refinement
    real(dp) :: area_plasma
    real(dp) :: area_coil
    real(dp) :: volume_plasma
    real(dp) :: volume_coil
    real(dp) :: net_poloidal_current_Amperes
    real(dp) :: net_toroidal_current_Amperes
    logical :: load_bnorm
    character(len=200) :: bnorm_filename
    real(dp) :: curpol
    integer :: nbf
    integer :: nlambda
    real(dp) :: lambda_min
    real(dp) :: lambda_max
    integer :: LAPACK_INFO
    integer :: LAPACK_LWORK
    real(dp) :: target_value
    real(dp) :: lambda_search_tolerance
    integer :: exit_code
    real(dp) :: chi2_B_target
    logical :: fixed_norm_sensitivity_option
    integer :: sensitivity_option
    integer :: sensitivity_symmetry_option
    integer :: nmax_sensitivity
    integer :: mmax_sensitivity
    real(dp) :: target_option_p
    real(dp) :: coil_plasma_dist_lse_p
    integer :: mnmax_sensitivity
    integer :: nomega_coil
    real(dp) :: coil_plasma_dist_min
    real(dp) :: coil_plasma_dist_max
    real(dp) :: coil_plasma_dist_min_lse
    real(dp) :: coil_plasma_dist_max_lse
    character(len=200) :: target_option
    real(dp), allocatable :: theta_plasma(:)
    real(dp), allocatable :: zeta_plasma(:)
    real(dp), allocatable :: zetal_plasma(:)
    real(dp), allocatable :: r_plasma(:,:,:)
    real(dp), allocatable :: drdtheta_plasma(:,:,:)
    real(dp), allocatable :: drdzeta_plasma(:,:,:)
    real(dp), allocatable :: normal_plasma(:,:,:)
    real(dp), allocatable :: g(:,:)
    real(dp), allocatable :: f_x(:,:)
    real(dp), allocatable :: f_y(:,:)
    real(dp), allocatable :: f_z(:,:)
    real(dp), allocatable :: f_Laplace_Beltrami(:,:)
    real(dp), allocatable :: h(:)
    real(dp), allocatable :: d_x(:)
    real(dp), allocatable :: d_y(:)
    real(dp), allocatable :: d_z(:)
    real(dp), allocatable :: d_Laplace_Beltrami(:)
    real(dp), allocatable :: Bnormal_from_plasma_current(:,:)
    real(dp), allocatable :: Bnormal_from_net_coil_currents(:,:)
    real(dp), allocatable :: matrix_B(:,:)
    real(dp), allocatable :: matrix_regularization(:,:)
    real(dp), allocatable :: inductance(:,:)
    real(dp), allocatable :: single_valued_current_potential_mn(:,:)
    real(dp), allocatable :: single_valued_current_potential_thetazeta(:,:,:)
    real(dp), allocatable :: current_potential(:,:,:)
    real(dp), allocatable :: RHS_B(:)
    real(dp), allocatable :: RHS_regularization(:)
    real(dp), allocatable :: Bnormal_total(:,:,:)
    real(dp), allocatable :: K2(:,:,:)
    real(dp), allocatable :: Laplace_Beltrami2(:,:,:)
    real(dp), allocatable :: chi2_B(:)
    real(dp), allocatable :: chi2_K(:)
    real(dp), allocatable :: max_Bnormal(:)
    real(dp), allocatable :: max_K(:)
    real(dp), allocatable :: chi2_Laplace_Beltrami(:)
    real(dp), allocatable :: lp_norm_K(:)
    real(dp), allocatable :: max_K_lse(:)
    real(dp), allocatable :: theta_coil(:)
    real(dp), allocatable :: zeta_coil(:)
    real(dp), allocatable :: zetal_coil(:)
    real(dp), allocatable :: r_coil(:,:,:)
    real(dp), allocatable :: drdtheta_coil(:,:,:)
    real(dp), allocatable :: drdzeta_coil(:,:,:)
    real(dp), allocatable :: normal_coil(:,:,:)
    real(dp), allocatable :: d2rdtheta2_coil(:,:,:)
    real(dp), allocatable :: d2rdthetadzeta_coil(:,:,:)
    real(dp), allocatable :: d2rdzeta2_coil(:,:,:)
    real(dp), allocatable :: norm_normal_plasma(:,:)
    real(dp), allocatable :: norm_normal_coil(:,:)
    real(dp), allocatable :: basis_functions(:,:)
    integer, allocatable :: xm_plasma(:)
    integer, allocatable :: xn_plasma(:)
    integer, allocatable :: xm_coil(:)
    integer, allocatable :: xn_coil(:)
    integer, allocatable :: xm_potential(:)
    integer, allocatable :: xn_potential(:)
    real(dp), allocatable :: rmns_plasma(:)
    real(dp), allocatable :: zmnc_plasma(:)
    real(dp), allocatable :: rmnc_plasma(:)
    real(dp), allocatable :: zmns_plasma(:)
    real(dp), allocatable :: rmns_coil(:)
    real(dp), allocatable :: zmnc_coil(:)
    real(dp), allocatable :: rmnc_coil(:)
    real(dp), allocatable :: zmns_coil(:)
    integer, allocatable :: bfn(:)
    integer, allocatable :: bfm(:)
    real(dp), allocatable :: bfs(:)
    real(dp), allocatable :: bfc(:)
    real(dp), allocatable :: lambda(:)
    real(dp), allocatable :: matrix(:,:)
    real(dp), allocatable :: this_current_potential(:,:)
    real(dp), allocatable :: RHS(:)
    real(dp), allocatable :: solution(:)
    real(dp), allocatable :: KDifference_x(:)
    real(dp), allocatable :: KDifference_y(:)
    real(dp), allocatable :: KDifference_z(:)
    real(dp), allocatable :: KDifference_Laplace_Beltrami(:)
    real(dp), allocatable :: this_K2_times_N(:,:)
    real(dp), allocatable :: this_Laplace_Beltrami2_times_N(:,:)
    real(dp), allocatable :: LAPACK_WORK(:)
    integer, allocatable :: LAPACK_IPIV(:)
    real(dp), allocatable :: L_p_norm_with_area(:)
    real(dp), allocatable :: dRMSKdomega(:,:)
    real(dp), allocatable :: darea_coildomega(:)
    integer, allocatable :: omega_coil(:)
    integer, allocatable :: xm_sensitivity(:)
    integer, allocatable :: xn_sensitivity(:)
    real(dp), allocatable :: dchi2Bdphi(:,:)
    real(dp), allocatable :: dddomega(:,:,:)
    real(dp), allocatable :: dfxdomega(:,:,:)
    real(dp), allocatable :: dfydomega(:,:,:)
    real(dp), allocatable :: dfzdomega(:,:,:)
    real(dp), allocatable :: dnorm_normaldomega(:,:,:)
    real(dp), allocatable :: dgdomega(:,:,:)
    real(dp), allocatable :: dnormxdomega(:,:,:)
    real(dp), allocatable :: dnormydomega(:,:,:)
    real(dp), allocatable :: dnormzdomega(:,:,:)
    real(dp), allocatable :: dchi2domega(:,:)
    real(dp), allocatable :: dchi2Kdomega(:,:)
    real(dp), allocatable :: dchi2Bdomega(:,:)
    real(dp), allocatable :: dchi2Kdomega_withoutadjoint(:,:)
    real(dp), allocatable :: dchi2Bdomega_withoutadjoint(:,:)
    real(dp), allocatable :: drdomega(:,:,:,:)
    real(dp), allocatable :: domegadxdtheta(:,:,:)
    real(dp), allocatable :: domegadxdzeta(:,:,:)
    real(dp), allocatable :: domegadydtheta(:,:,:)
    real(dp), allocatable :: domegadydzeta(:,:,:)
    real(dp), allocatable :: domegadzdtheta(:,:,:)
    real(dp), allocatable :: domegadzdzeta(:,:,:)
    real(dp), allocatable :: dhdomega(:,:)
    real(dp), allocatable :: domegadx(:,:)
    real(dp), allocatable :: domegady(:,:)
    real(dp), allocatable :: domegadz(:,:)
    real(dp), allocatable :: q_K(:,:)
    real(dp), allocatable :: q_B(:,:)
    real(dp), allocatable :: dFdomega(:,:)
    real(dp), allocatable :: dRHS_Bdomega(:,:)
    real(dp), allocatable :: dRHS_Kdomega(:,:)
    real(dp), allocatable :: dmatrix_Kdomega(:,:,:)
    real(dp), allocatable :: dmatrix_Bdomega(:,:,:)
    real(dp), allocatable :: dvolume_coildomega(:)
    real(dp), allocatable :: dcoil_plasma_dist_mindomega(:)
  end type regcoil_context

contains

  subroutine regcoil_context_init(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_reset(ctx)
  end subroutine regcoil_context_init

  subroutine regcoil_context_reset(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_deallocate(ctx)
    ctx%general_option = 1
    ctx%verbose = .true.
    ctx%omp_num_threads = 0
    ctx%regularization_term_option = regularization_term_option_chi2_K
    ctx%ntheta_plasma = 64
    ctx%nzeta_plasma = 64
    ctx%nzetal_plasma = 0
    ctx%ntheta_coil = 64
    ctx%nzeta_coil = 64
    ctx%nzetal_coil = 0
    ctx%geometry_option_plasma = 0
    ctx%geometry_option_coil = 0
    ctx%R0_plasma = 10.0
    ctx%R0_coil = 10.0
    ctx%a_plasma = 0.5
    ctx%a_coil = 1.0
    ctx%separation = 0.2
    ctx%wout_filename = ""
    ctx%shape_filename_plasma = ""
    ctx%nescin_filename = "nescin.out"
    ctx%nescout_filename = ""
    ctx%efit_filename = ""
    ctx%output_filename = ""
    ctx%dtheta_plasma = 0.0_dp
    ctx%dzeta_plasma = 0.0_dp
    ctx%dtheta_coil = 0.0_dp
    ctx%dzeta_coil = 0.0_dp
    ctx%mpol_potential = 12
    ctx%ntor_potential = 12
    ctx%mnmax_plasma = 0
    ctx%mnmax_coil = 0
    ctx%mnmax_potential = 0
    ctx%num_basis_functions = 0
    ctx%nfp = 0
    ctx%lasym = .false.
    ctx%max_mpol_coil = 24
    ctx%max_ntor_coil = 24
    ctx%mpol_coil_filter = 24
    ctx%ntor_coil_filter = 24
    ctx%save_level = 3
    ctx%nfp_imposed = 1
    ctx%symmetry_option = 1
    ctx%total_time = 0.0_dp
    ctx%efit_num_modes = 10
    ctx%efit_psiN = 0.98
    ctx%constant_arclength_tolerance = 1.0e-6
    ctx%mpol_transform_refinement = 5
    ctx%ntor_transform_refinement = 1
    ctx%area_plasma = 0.0_dp
    ctx%area_coil = 0.0_dp
    ctx%volume_plasma = 0.0_dp
    ctx%volume_coil = 0.0_dp
    ctx%net_poloidal_current_Amperes = 1
    ctx%net_toroidal_current_Amperes = 0
    ctx%load_bnorm = .false.
    ctx%bnorm_filename = ""
    ctx%curpol = 1
    ctx%nbf = 0
    ctx%nlambda = 4
    ctx%lambda_min = 1.0d-19
    ctx%lambda_max = 1.0d-13
    ctx%LAPACK_INFO = 0
    ctx%LAPACK_LWORK = 0
    ctx%target_value = 8.0d+6
    ctx%lambda_search_tolerance = 1.0d-5
    ctx%exit_code = 0
    ctx%chi2_B_target = 0
    ctx%fixed_norm_sensitivity_option = .false.
    ctx%sensitivity_option = 1
    ctx%sensitivity_symmetry_option = 1
    ctx%nmax_sensitivity = 1
    ctx%mmax_sensitivity = 1
    ctx%target_option_p = 4.0
    ctx%coil_plasma_dist_lse_p = 1.0d4
    ctx%mnmax_sensitivity = 0
    ctx%nomega_coil = 0
    ctx%coil_plasma_dist_min = 0.0_dp
    ctx%coil_plasma_dist_max = 0.0_dp
    ctx%coil_plasma_dist_min_lse = 0.0_dp
    ctx%coil_plasma_dist_max_lse = 0.0_dp
    ctx%target_option = target_option_max_K
  end subroutine regcoil_context_reset

  subroutine regcoil_context_destroy(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_deallocate(ctx)
  end subroutine regcoil_context_destroy

  subroutine regcoil_context_deallocate(ctx)
    type(regcoil_context), intent(inout) :: ctx
    if (allocated(ctx%theta_plasma)) deallocate(ctx%theta_plasma)
    if (allocated(ctx%zeta_plasma)) deallocate(ctx%zeta_plasma)
    if (allocated(ctx%zetal_plasma)) deallocate(ctx%zetal_plasma)
    if (allocated(ctx%r_plasma)) deallocate(ctx%r_plasma)
    if (allocated(ctx%drdtheta_plasma)) deallocate(ctx%drdtheta_plasma)
    if (allocated(ctx%drdzeta_plasma)) deallocate(ctx%drdzeta_plasma)
    if (allocated(ctx%normal_plasma)) deallocate(ctx%normal_plasma)
    if (allocated(ctx%g)) deallocate(ctx%g)
    if (allocated(ctx%f_x)) deallocate(ctx%f_x)
    if (allocated(ctx%f_y)) deallocate(ctx%f_y)
    if (allocated(ctx%f_z)) deallocate(ctx%f_z)
    if (allocated(ctx%f_Laplace_Beltrami)) deallocate(ctx%f_Laplace_Beltrami)
    if (allocated(ctx%h)) deallocate(ctx%h)
    if (allocated(ctx%d_x)) deallocate(ctx%d_x)
    if (allocated(ctx%d_y)) deallocate(ctx%d_y)
    if (allocated(ctx%d_z)) deallocate(ctx%d_z)
    if (allocated(ctx%d_Laplace_Beltrami)) deallocate(ctx%d_Laplace_Beltrami)
    if (allocated(ctx%Bnormal_from_plasma_current)) deallocate(ctx%Bnormal_from_plasma_current)
    if (allocated(ctx%Bnormal_from_net_coil_currents)) deallocate(ctx%Bnormal_from_net_coil_currents)
    if (allocated(ctx%matrix_B)) deallocate(ctx%matrix_B)
    if (allocated(ctx%matrix_regularization)) deallocate(ctx%matrix_regularization)
    if (allocated(ctx%inductance)) deallocate(ctx%inductance)
    if (allocated(ctx%single_valued_current_potential_mn)) deallocate(ctx%single_valued_current_potential_mn)
    if (allocated(ctx%single_valued_current_potential_thetazeta)) deallocate(ctx%single_valued_current_potential_thetazeta)
    if (allocated(ctx%current_potential)) deallocate(ctx%current_potential)
    if (allocated(ctx%RHS_B)) deallocate(ctx%RHS_B)
    if (allocated(ctx%RHS_regularization)) deallocate(ctx%RHS_regularization)
    if (allocated(ctx%Bnormal_total)) deallocate(ctx%Bnormal_total)
    if (allocated(ctx%K2)) deallocate(ctx%K2)
    if (allocated(ctx%Laplace_Beltrami2)) deallocate(ctx%Laplace_Beltrami2)
    if (allocated(ctx%chi2_B)) deallocate(ctx%chi2_B)
    if (allocated(ctx%chi2_K)) deallocate(ctx%chi2_K)
    if (allocated(ctx%max_Bnormal)) deallocate(ctx%max_Bnormal)
    if (allocated(ctx%max_K)) deallocate(ctx%max_K)
    if (allocated(ctx%chi2_Laplace_Beltrami)) deallocate(ctx%chi2_Laplace_Beltrami)
    if (allocated(ctx%lp_norm_K)) deallocate(ctx%lp_norm_K)
    if (allocated(ctx%max_K_lse)) deallocate(ctx%max_K_lse)
    if (allocated(ctx%theta_coil)) deallocate(ctx%theta_coil)
    if (allocated(ctx%zeta_coil)) deallocate(ctx%zeta_coil)
    if (allocated(ctx%zetal_coil)) deallocate(ctx%zetal_coil)
    if (allocated(ctx%r_coil)) deallocate(ctx%r_coil)
    if (allocated(ctx%drdtheta_coil)) deallocate(ctx%drdtheta_coil)
    if (allocated(ctx%drdzeta_coil)) deallocate(ctx%drdzeta_coil)
    if (allocated(ctx%normal_coil)) deallocate(ctx%normal_coil)
    if (allocated(ctx%d2rdtheta2_coil)) deallocate(ctx%d2rdtheta2_coil)
    if (allocated(ctx%d2rdthetadzeta_coil)) deallocate(ctx%d2rdthetadzeta_coil)
    if (allocated(ctx%d2rdzeta2_coil)) deallocate(ctx%d2rdzeta2_coil)
    if (allocated(ctx%norm_normal_plasma)) deallocate(ctx%norm_normal_plasma)
    if (allocated(ctx%norm_normal_coil)) deallocate(ctx%norm_normal_coil)
    if (allocated(ctx%basis_functions)) deallocate(ctx%basis_functions)
    if (allocated(ctx%xm_plasma)) deallocate(ctx%xm_plasma)
    if (allocated(ctx%xn_plasma)) deallocate(ctx%xn_plasma)
    if (allocated(ctx%xm_coil)) deallocate(ctx%xm_coil)
    if (allocated(ctx%xn_coil)) deallocate(ctx%xn_coil)
    if (allocated(ctx%xm_potential)) deallocate(ctx%xm_potential)
    if (allocated(ctx%xn_potential)) deallocate(ctx%xn_potential)
    if (allocated(ctx%rmns_plasma)) deallocate(ctx%rmns_plasma)
    if (allocated(ctx%zmnc_plasma)) deallocate(ctx%zmnc_plasma)
    if (allocated(ctx%rmnc_plasma)) deallocate(ctx%rmnc_plasma)
    if (allocated(ctx%zmns_plasma)) deallocate(ctx%zmns_plasma)
    if (allocated(ctx%rmns_coil)) deallocate(ctx%rmns_coil)
    if (allocated(ctx%zmnc_coil)) deallocate(ctx%zmnc_coil)
    if (allocated(ctx%rmnc_coil)) deallocate(ctx%rmnc_coil)
    if (allocated(ctx%zmns_coil)) deallocate(ctx%zmns_coil)
    if (allocated(ctx%bfn)) deallocate(ctx%bfn)
    if (allocated(ctx%bfm)) deallocate(ctx%bfm)
    if (allocated(ctx%bfs)) deallocate(ctx%bfs)
    if (allocated(ctx%bfc)) deallocate(ctx%bfc)
    if (allocated(ctx%lambda)) deallocate(ctx%lambda)
    if (allocated(ctx%matrix)) deallocate(ctx%matrix)
    if (allocated(ctx%this_current_potential)) deallocate(ctx%this_current_potential)
    if (allocated(ctx%RHS)) deallocate(ctx%RHS)
    if (allocated(ctx%solution)) deallocate(ctx%solution)
    if (allocated(ctx%KDifference_x)) deallocate(ctx%KDifference_x)
    if (allocated(ctx%KDifference_y)) deallocate(ctx%KDifference_y)
    if (allocated(ctx%KDifference_z)) deallocate(ctx%KDifference_z)
    if (allocated(ctx%KDifference_Laplace_Beltrami)) deallocate(ctx%KDifference_Laplace_Beltrami)
    if (allocated(ctx%this_K2_times_N)) deallocate(ctx%this_K2_times_N)
    if (allocated(ctx%this_Laplace_Beltrami2_times_N)) deallocate(ctx%this_Laplace_Beltrami2_times_N)
    if (allocated(ctx%LAPACK_WORK)) deallocate(ctx%LAPACK_WORK)
    if (allocated(ctx%LAPACK_IPIV)) deallocate(ctx%LAPACK_IPIV)
    if (allocated(ctx%L_p_norm_with_area)) deallocate(ctx%L_p_norm_with_area)
    if (allocated(ctx%dRMSKdomega)) deallocate(ctx%dRMSKdomega)
    if (allocated(ctx%darea_coildomega)) deallocate(ctx%darea_coildomega)
    if (allocated(ctx%omega_coil)) deallocate(ctx%omega_coil)
    if (allocated(ctx%xm_sensitivity)) deallocate(ctx%xm_sensitivity)
    if (allocated(ctx%xn_sensitivity)) deallocate(ctx%xn_sensitivity)
    if (allocated(ctx%dchi2Bdphi)) deallocate(ctx%dchi2Bdphi)
    if (allocated(ctx%dddomega)) deallocate(ctx%dddomega)
    if (allocated(ctx%dfxdomega)) deallocate(ctx%dfxdomega)
    if (allocated(ctx%dfydomega)) deallocate(ctx%dfydomega)
    if (allocated(ctx%dfzdomega)) deallocate(ctx%dfzdomega)
    if (allocated(ctx%dnorm_normaldomega)) deallocate(ctx%dnorm_normaldomega)
    if (allocated(ctx%dgdomega)) deallocate(ctx%dgdomega)
    if (allocated(ctx%dnormxdomega)) deallocate(ctx%dnormxdomega)
    if (allocated(ctx%dnormydomega)) deallocate(ctx%dnormydomega)
    if (allocated(ctx%dnormzdomega)) deallocate(ctx%dnormzdomega)
    if (allocated(ctx%dchi2domega)) deallocate(ctx%dchi2domega)
    if (allocated(ctx%dchi2Kdomega)) deallocate(ctx%dchi2Kdomega)
    if (allocated(ctx%dchi2Bdomega)) deallocate(ctx%dchi2Bdomega)
    if (allocated(ctx%dchi2Kdomega_withoutadjoint)) deallocate(ctx%dchi2Kdomega_withoutadjoint)
    if (allocated(ctx%dchi2Bdomega_withoutadjoint)) deallocate(ctx%dchi2Bdomega_withoutadjoint)
    if (allocated(ctx%drdomega)) deallocate(ctx%drdomega)
    if (allocated(ctx%domegadxdtheta)) deallocate(ctx%domegadxdtheta)
    if (allocated(ctx%domegadxdzeta)) deallocate(ctx%domegadxdzeta)
    if (allocated(ctx%domegadydtheta)) deallocate(ctx%domegadydtheta)
    if (allocated(ctx%domegadydzeta)) deallocate(ctx%domegadydzeta)
    if (allocated(ctx%domegadzdtheta)) deallocate(ctx%domegadzdtheta)
    if (allocated(ctx%domegadzdzeta)) deallocate(ctx%domegadzdzeta)
    if (allocated(ctx%dhdomega)) deallocate(ctx%dhdomega)
    if (allocated(ctx%domegadx)) deallocate(ctx%domegadx)
    if (allocated(ctx%domegady)) deallocate(ctx%domegady)
    if (allocated(ctx%domegadz)) deallocate(ctx%domegadz)
    if (allocated(ctx%q_K)) deallocate(ctx%q_K)
    if (allocated(ctx%q_B)) deallocate(ctx%q_B)
    if (allocated(ctx%dFdomega)) deallocate(ctx%dFdomega)
    if (allocated(ctx%dRHS_Bdomega)) deallocate(ctx%dRHS_Bdomega)
    if (allocated(ctx%dRHS_Kdomega)) deallocate(ctx%dRHS_Kdomega)
    if (allocated(ctx%dmatrix_Kdomega)) deallocate(ctx%dmatrix_Kdomega)
    if (allocated(ctx%dmatrix_Bdomega)) deallocate(ctx%dmatrix_Bdomega)
    if (allocated(ctx%dvolume_coildomega)) deallocate(ctx%dvolume_coildomega)
    if (allocated(ctx%dcoil_plasma_dist_mindomega)) deallocate(ctx%dcoil_plasma_dist_mindomega)
  end subroutine regcoil_context_deallocate

  subroutine regcoil_context_to_module(ctx)
    type(regcoil_context), intent(inout) :: ctx
    general_option = ctx%general_option
    verbose = ctx%verbose
    omp_num_threads = ctx%omp_num_threads
    regularization_term_option = ctx%regularization_term_option
    ntheta_plasma = ctx%ntheta_plasma
    nzeta_plasma = ctx%nzeta_plasma
    nzetal_plasma = ctx%nzetal_plasma
    ntheta_coil = ctx%ntheta_coil
    nzeta_coil = ctx%nzeta_coil
    nzetal_coil = ctx%nzetal_coil
    geometry_option_plasma = ctx%geometry_option_plasma
    geometry_option_coil = ctx%geometry_option_coil
    R0_plasma = ctx%R0_plasma
    R0_coil = ctx%R0_coil
    a_plasma = ctx%a_plasma
    a_coil = ctx%a_coil
    separation = ctx%separation
    wout_filename = ctx%wout_filename
    shape_filename_plasma = ctx%shape_filename_plasma
    nescin_filename = ctx%nescin_filename
    nescout_filename = ctx%nescout_filename
    efit_filename = ctx%efit_filename
    output_filename = ctx%output_filename
    dtheta_plasma = ctx%dtheta_plasma
    dzeta_plasma = ctx%dzeta_plasma
    dtheta_coil = ctx%dtheta_coil
    dzeta_coil = ctx%dzeta_coil
    mpol_potential = ctx%mpol_potential
    ntor_potential = ctx%ntor_potential
    mnmax_plasma = ctx%mnmax_plasma
    mnmax_coil = ctx%mnmax_coil
    mnmax_potential = ctx%mnmax_potential
    num_basis_functions = ctx%num_basis_functions
    nfp = ctx%nfp
    lasym = ctx%lasym
    max_mpol_coil = ctx%max_mpol_coil
    max_ntor_coil = ctx%max_ntor_coil
    mpol_coil_filter = ctx%mpol_coil_filter
    ntor_coil_filter = ctx%ntor_coil_filter
    save_level = ctx%save_level
    nfp_imposed = ctx%nfp_imposed
    symmetry_option = ctx%symmetry_option
    total_time = ctx%total_time
    efit_num_modes = ctx%efit_num_modes
    efit_psiN = ctx%efit_psiN
    constant_arclength_tolerance = ctx%constant_arclength_tolerance
    mpol_transform_refinement = ctx%mpol_transform_refinement
    ntor_transform_refinement = ctx%ntor_transform_refinement
    area_plasma = ctx%area_plasma
    area_coil = ctx%area_coil
    volume_plasma = ctx%volume_plasma
    volume_coil = ctx%volume_coil
    net_poloidal_current_Amperes = ctx%net_poloidal_current_Amperes
    net_toroidal_current_Amperes = ctx%net_toroidal_current_Amperes
    load_bnorm = ctx%load_bnorm
    bnorm_filename = ctx%bnorm_filename
    curpol = ctx%curpol
    nbf = ctx%nbf
    nlambda = ctx%nlambda
    lambda_min = ctx%lambda_min
    lambda_max = ctx%lambda_max
    LAPACK_INFO = ctx%LAPACK_INFO
    LAPACK_LWORK = ctx%LAPACK_LWORK
    target_value = ctx%target_value
    lambda_search_tolerance = ctx%lambda_search_tolerance
    exit_code = ctx%exit_code
    chi2_B_target = ctx%chi2_B_target
    fixed_norm_sensitivity_option = ctx%fixed_norm_sensitivity_option
    sensitivity_option = ctx%sensitivity_option
    sensitivity_symmetry_option = ctx%sensitivity_symmetry_option
    nmax_sensitivity = ctx%nmax_sensitivity
    mmax_sensitivity = ctx%mmax_sensitivity
    target_option_p = ctx%target_option_p
    coil_plasma_dist_lse_p = ctx%coil_plasma_dist_lse_p
    mnmax_sensitivity = ctx%mnmax_sensitivity
    nomega_coil = ctx%nomega_coil
    coil_plasma_dist_min = ctx%coil_plasma_dist_min
    coil_plasma_dist_max = ctx%coil_plasma_dist_max
    coil_plasma_dist_min_lse = ctx%coil_plasma_dist_min_lse
    coil_plasma_dist_max_lse = ctx%coil_plasma_dist_max_lse
    target_option = ctx%target_option
    if (omp_num_threads > 0) call omp_set_num_threads(omp_num_threads)
    if (allocated(ctx%theta_plasma)) then
        call move_alloc(ctx%theta_plasma, theta_plasma)
      else
        if (allocated(theta_plasma)) deallocate(theta_plasma)
      end if
    if (allocated(ctx%zeta_plasma)) then
        call move_alloc(ctx%zeta_plasma, zeta_plasma)
      else
        if (allocated(zeta_plasma)) deallocate(zeta_plasma)
      end if
    if (allocated(ctx%zetal_plasma)) then
        call move_alloc(ctx%zetal_plasma, zetal_plasma)
      else
        if (allocated(zetal_plasma)) deallocate(zetal_plasma)
      end if
    if (allocated(ctx%r_plasma)) then
        call move_alloc(ctx%r_plasma, r_plasma)
      else
        if (allocated(r_plasma)) deallocate(r_plasma)
      end if
    if (allocated(ctx%drdtheta_plasma)) then
        call move_alloc(ctx%drdtheta_plasma, drdtheta_plasma)
      else
        if (allocated(drdtheta_plasma)) deallocate(drdtheta_plasma)
      end if
    if (allocated(ctx%drdzeta_plasma)) then
        call move_alloc(ctx%drdzeta_plasma, drdzeta_plasma)
      else
        if (allocated(drdzeta_plasma)) deallocate(drdzeta_plasma)
      end if
    if (allocated(ctx%normal_plasma)) then
        call move_alloc(ctx%normal_plasma, normal_plasma)
      else
        if (allocated(normal_plasma)) deallocate(normal_plasma)
      end if
    if (allocated(ctx%g)) then
        call move_alloc(ctx%g, g)
      else
        if (allocated(g)) deallocate(g)
      end if
    if (allocated(ctx%f_x)) then
        call move_alloc(ctx%f_x, f_x)
      else
        if (allocated(f_x)) deallocate(f_x)
      end if
    if (allocated(ctx%f_y)) then
        call move_alloc(ctx%f_y, f_y)
      else
        if (allocated(f_y)) deallocate(f_y)
      end if
    if (allocated(ctx%f_z)) then
        call move_alloc(ctx%f_z, f_z)
      else
        if (allocated(f_z)) deallocate(f_z)
      end if
    if (allocated(ctx%f_Laplace_Beltrami)) then
        call move_alloc(ctx%f_Laplace_Beltrami, f_Laplace_Beltrami)
      else
        if (allocated(f_Laplace_Beltrami)) deallocate(f_Laplace_Beltrami)
      end if
    if (allocated(ctx%h)) then
        call move_alloc(ctx%h, h)
      else
        if (allocated(h)) deallocate(h)
      end if
    if (allocated(ctx%d_x)) then
        call move_alloc(ctx%d_x, d_x)
      else
        if (allocated(d_x)) deallocate(d_x)
      end if
    if (allocated(ctx%d_y)) then
        call move_alloc(ctx%d_y, d_y)
      else
        if (allocated(d_y)) deallocate(d_y)
      end if
    if (allocated(ctx%d_z)) then
        call move_alloc(ctx%d_z, d_z)
      else
        if (allocated(d_z)) deallocate(d_z)
      end if
    if (allocated(ctx%d_Laplace_Beltrami)) then
        call move_alloc(ctx%d_Laplace_Beltrami, d_Laplace_Beltrami)
      else
        if (allocated(d_Laplace_Beltrami)) deallocate(d_Laplace_Beltrami)
      end if
    if (allocated(ctx%Bnormal_from_plasma_current)) then
        call move_alloc(ctx%Bnormal_from_plasma_current, Bnormal_from_plasma_current)
      else
        if (allocated(Bnormal_from_plasma_current)) deallocate(Bnormal_from_plasma_current)
      end if
    if (allocated(ctx%Bnormal_from_net_coil_currents)) then
        call move_alloc(ctx%Bnormal_from_net_coil_currents, Bnormal_from_net_coil_currents)
      else
        if (allocated(Bnormal_from_net_coil_currents)) deallocate(Bnormal_from_net_coil_currents)
      end if
    if (allocated(ctx%matrix_B)) then
        call move_alloc(ctx%matrix_B, matrix_B)
      else
        if (allocated(matrix_B)) deallocate(matrix_B)
      end if
    if (allocated(ctx%matrix_regularization)) then
        call move_alloc(ctx%matrix_regularization, matrix_regularization)
      else
        if (allocated(matrix_regularization)) deallocate(matrix_regularization)
      end if
    if (allocated(ctx%inductance)) then
        call move_alloc(ctx%inductance, inductance)
      else
        if (allocated(inductance)) deallocate(inductance)
      end if
    if (allocated(ctx%single_valued_current_potential_mn)) then
        call move_alloc(ctx%single_valued_current_potential_mn, single_valued_current_potential_mn)
      else
        if (allocated(single_valued_current_potential_mn)) deallocate(single_valued_current_potential_mn)
      end if
    if (allocated(ctx%single_valued_current_potential_thetazeta)) then
        call move_alloc(ctx%single_valued_current_potential_thetazeta, single_valued_current_potential_thetazeta)
      else
        if (allocated(single_valued_current_potential_thetazeta)) deallocate(single_valued_current_potential_thetazeta)
      end if
    if (allocated(ctx%current_potential)) then
        call move_alloc(ctx%current_potential, current_potential)
      else
        if (allocated(current_potential)) deallocate(current_potential)
      end if
    if (allocated(ctx%RHS_B)) then
        call move_alloc(ctx%RHS_B, RHS_B)
      else
        if (allocated(RHS_B)) deallocate(RHS_B)
      end if
    if (allocated(ctx%RHS_regularization)) then
        call move_alloc(ctx%RHS_regularization, RHS_regularization)
      else
        if (allocated(RHS_regularization)) deallocate(RHS_regularization)
      end if
    if (allocated(ctx%Bnormal_total)) then
        call move_alloc(ctx%Bnormal_total, Bnormal_total)
      else
        if (allocated(Bnormal_total)) deallocate(Bnormal_total)
      end if
    if (allocated(ctx%K2)) then
        call move_alloc(ctx%K2, K2)
      else
        if (allocated(K2)) deallocate(K2)
      end if
    if (allocated(ctx%Laplace_Beltrami2)) then
        call move_alloc(ctx%Laplace_Beltrami2, Laplace_Beltrami2)
      else
        if (allocated(Laplace_Beltrami2)) deallocate(Laplace_Beltrami2)
      end if
    if (allocated(ctx%chi2_B)) then
        call move_alloc(ctx%chi2_B, chi2_B)
      else
        if (allocated(chi2_B)) deallocate(chi2_B)
      end if
    if (allocated(ctx%chi2_K)) then
        call move_alloc(ctx%chi2_K, chi2_K)
      else
        if (allocated(chi2_K)) deallocate(chi2_K)
      end if
    if (allocated(ctx%max_Bnormal)) then
        call move_alloc(ctx%max_Bnormal, max_Bnormal)
      else
        if (allocated(max_Bnormal)) deallocate(max_Bnormal)
      end if
    if (allocated(ctx%max_K)) then
        call move_alloc(ctx%max_K, max_K)
      else
        if (allocated(max_K)) deallocate(max_K)
      end if
    if (allocated(ctx%chi2_Laplace_Beltrami)) then
        call move_alloc(ctx%chi2_Laplace_Beltrami, chi2_Laplace_Beltrami)
      else
        if (allocated(chi2_Laplace_Beltrami)) deallocate(chi2_Laplace_Beltrami)
      end if
    if (allocated(ctx%lp_norm_K)) then
        call move_alloc(ctx%lp_norm_K, lp_norm_K)
      else
        if (allocated(lp_norm_K)) deallocate(lp_norm_K)
      end if
    if (allocated(ctx%max_K_lse)) then
        call move_alloc(ctx%max_K_lse, max_K_lse)
      else
        if (allocated(max_K_lse)) deallocate(max_K_lse)
      end if
    if (allocated(ctx%theta_coil)) then
        call move_alloc(ctx%theta_coil, theta_coil)
      else
        if (allocated(theta_coil)) deallocate(theta_coil)
      end if
    if (allocated(ctx%zeta_coil)) then
        call move_alloc(ctx%zeta_coil, zeta_coil)
      else
        if (allocated(zeta_coil)) deallocate(zeta_coil)
      end if
    if (allocated(ctx%zetal_coil)) then
        call move_alloc(ctx%zetal_coil, zetal_coil)
      else
        if (allocated(zetal_coil)) deallocate(zetal_coil)
      end if
    if (allocated(ctx%r_coil)) then
        call move_alloc(ctx%r_coil, r_coil)
      else
        if (allocated(r_coil)) deallocate(r_coil)
      end if
    if (allocated(ctx%drdtheta_coil)) then
        call move_alloc(ctx%drdtheta_coil, drdtheta_coil)
      else
        if (allocated(drdtheta_coil)) deallocate(drdtheta_coil)
      end if
    if (allocated(ctx%drdzeta_coil)) then
        call move_alloc(ctx%drdzeta_coil, drdzeta_coil)
      else
        if (allocated(drdzeta_coil)) deallocate(drdzeta_coil)
      end if
    if (allocated(ctx%normal_coil)) then
        call move_alloc(ctx%normal_coil, normal_coil)
      else
        if (allocated(normal_coil)) deallocate(normal_coil)
      end if
    if (allocated(ctx%d2rdtheta2_coil)) then
        call move_alloc(ctx%d2rdtheta2_coil, d2rdtheta2_coil)
      else
        if (allocated(d2rdtheta2_coil)) deallocate(d2rdtheta2_coil)
      end if
    if (allocated(ctx%d2rdthetadzeta_coil)) then
        call move_alloc(ctx%d2rdthetadzeta_coil, d2rdthetadzeta_coil)
      else
        if (allocated(d2rdthetadzeta_coil)) deallocate(d2rdthetadzeta_coil)
      end if
    if (allocated(ctx%d2rdzeta2_coil)) then
        call move_alloc(ctx%d2rdzeta2_coil, d2rdzeta2_coil)
      else
        if (allocated(d2rdzeta2_coil)) deallocate(d2rdzeta2_coil)
      end if
    if (allocated(ctx%norm_normal_plasma)) then
        call move_alloc(ctx%norm_normal_plasma, norm_normal_plasma)
      else
        if (allocated(norm_normal_plasma)) deallocate(norm_normal_plasma)
      end if
    if (allocated(ctx%norm_normal_coil)) then
        call move_alloc(ctx%norm_normal_coil, norm_normal_coil)
      else
        if (allocated(norm_normal_coil)) deallocate(norm_normal_coil)
      end if
    if (allocated(ctx%basis_functions)) then
        call move_alloc(ctx%basis_functions, basis_functions)
      else
        if (allocated(basis_functions)) deallocate(basis_functions)
      end if
    if (allocated(ctx%xm_plasma)) then
        call move_alloc(ctx%xm_plasma, xm_plasma)
      else
        if (allocated(xm_plasma)) deallocate(xm_plasma)
      end if
    if (allocated(ctx%xn_plasma)) then
        call move_alloc(ctx%xn_plasma, xn_plasma)
      else
        if (allocated(xn_plasma)) deallocate(xn_plasma)
      end if
    if (allocated(ctx%xm_coil)) then
        call move_alloc(ctx%xm_coil, xm_coil)
      else
        if (allocated(xm_coil)) deallocate(xm_coil)
      end if
    if (allocated(ctx%xn_coil)) then
        call move_alloc(ctx%xn_coil, xn_coil)
      else
        if (allocated(xn_coil)) deallocate(xn_coil)
      end if
    if (allocated(ctx%xm_potential)) then
        call move_alloc(ctx%xm_potential, xm_potential)
      else
        if (allocated(xm_potential)) deallocate(xm_potential)
      end if
    if (allocated(ctx%xn_potential)) then
        call move_alloc(ctx%xn_potential, xn_potential)
      else
        if (allocated(xn_potential)) deallocate(xn_potential)
      end if
    if (allocated(ctx%rmns_plasma)) then
        call move_alloc(ctx%rmns_plasma, rmns_plasma)
      else
        if (allocated(rmns_plasma)) deallocate(rmns_plasma)
      end if
    if (allocated(ctx%zmnc_plasma)) then
        call move_alloc(ctx%zmnc_plasma, zmnc_plasma)
      else
        if (allocated(zmnc_plasma)) deallocate(zmnc_plasma)
      end if
    if (allocated(ctx%rmnc_plasma)) then
        call move_alloc(ctx%rmnc_plasma, rmnc_plasma)
      else
        if (allocated(rmnc_plasma)) deallocate(rmnc_plasma)
      end if
    if (allocated(ctx%zmns_plasma)) then
        call move_alloc(ctx%zmns_plasma, zmns_plasma)
      else
        if (allocated(zmns_plasma)) deallocate(zmns_plasma)
      end if
    if (allocated(ctx%rmns_coil)) then
        call move_alloc(ctx%rmns_coil, rmns_coil)
      else
        if (allocated(rmns_coil)) deallocate(rmns_coil)
      end if
    if (allocated(ctx%zmnc_coil)) then
        call move_alloc(ctx%zmnc_coil, zmnc_coil)
      else
        if (allocated(zmnc_coil)) deallocate(zmnc_coil)
      end if
    if (allocated(ctx%rmnc_coil)) then
        call move_alloc(ctx%rmnc_coil, rmnc_coil)
      else
        if (allocated(rmnc_coil)) deallocate(rmnc_coil)
      end if
    if (allocated(ctx%zmns_coil)) then
        call move_alloc(ctx%zmns_coil, zmns_coil)
      else
        if (allocated(zmns_coil)) deallocate(zmns_coil)
      end if
    if (allocated(ctx%bfn)) then
        call move_alloc(ctx%bfn, bfn)
      else
        if (allocated(bfn)) deallocate(bfn)
      end if
    if (allocated(ctx%bfm)) then
        call move_alloc(ctx%bfm, bfm)
      else
        if (allocated(bfm)) deallocate(bfm)
      end if
    if (allocated(ctx%bfs)) then
        call move_alloc(ctx%bfs, bfs)
      else
        if (allocated(bfs)) deallocate(bfs)
      end if
    if (allocated(ctx%bfc)) then
        call move_alloc(ctx%bfc, bfc)
      else
        if (allocated(bfc)) deallocate(bfc)
      end if
    if (allocated(ctx%lambda)) then
        call move_alloc(ctx%lambda, lambda)
      else
        if (allocated(lambda)) deallocate(lambda)
      end if
    if (allocated(ctx%matrix)) then
        call move_alloc(ctx%matrix, matrix)
      else
        if (allocated(matrix)) deallocate(matrix)
      end if
    if (allocated(ctx%this_current_potential)) then
        call move_alloc(ctx%this_current_potential, this_current_potential)
      else
        if (allocated(this_current_potential)) deallocate(this_current_potential)
      end if
    if (allocated(ctx%RHS)) then
        call move_alloc(ctx%RHS, RHS)
      else
        if (allocated(RHS)) deallocate(RHS)
      end if
    if (allocated(ctx%solution)) then
        call move_alloc(ctx%solution, solution)
      else
        if (allocated(solution)) deallocate(solution)
      end if
    if (allocated(ctx%KDifference_x)) then
        call move_alloc(ctx%KDifference_x, KDifference_x)
      else
        if (allocated(KDifference_x)) deallocate(KDifference_x)
      end if
    if (allocated(ctx%KDifference_y)) then
        call move_alloc(ctx%KDifference_y, KDifference_y)
      else
        if (allocated(KDifference_y)) deallocate(KDifference_y)
      end if
    if (allocated(ctx%KDifference_z)) then
        call move_alloc(ctx%KDifference_z, KDifference_z)
      else
        if (allocated(KDifference_z)) deallocate(KDifference_z)
      end if
    if (allocated(ctx%KDifference_Laplace_Beltrami)) then
        call move_alloc(ctx%KDifference_Laplace_Beltrami, KDifference_Laplace_Beltrami)
      else
        if (allocated(KDifference_Laplace_Beltrami)) deallocate(KDifference_Laplace_Beltrami)
      end if
    if (allocated(ctx%this_K2_times_N)) then
        call move_alloc(ctx%this_K2_times_N, this_K2_times_N)
      else
        if (allocated(this_K2_times_N)) deallocate(this_K2_times_N)
      end if
    if (allocated(ctx%this_Laplace_Beltrami2_times_N)) then
        call move_alloc(ctx%this_Laplace_Beltrami2_times_N, this_Laplace_Beltrami2_times_N)
      else
        if (allocated(this_Laplace_Beltrami2_times_N)) deallocate(this_Laplace_Beltrami2_times_N)
      end if
    if (allocated(ctx%LAPACK_WORK)) then
        call move_alloc(ctx%LAPACK_WORK, LAPACK_WORK)
      else
        if (allocated(LAPACK_WORK)) deallocate(LAPACK_WORK)
      end if
    if (allocated(ctx%LAPACK_IPIV)) then
        call move_alloc(ctx%LAPACK_IPIV, LAPACK_IPIV)
      else
        if (allocated(LAPACK_IPIV)) deallocate(LAPACK_IPIV)
      end if
    if (allocated(ctx%L_p_norm_with_area)) then
        call move_alloc(ctx%L_p_norm_with_area, L_p_norm_with_area)
      else
        if (allocated(L_p_norm_with_area)) deallocate(L_p_norm_with_area)
      end if
    if (allocated(ctx%dRMSKdomega)) then
        call move_alloc(ctx%dRMSKdomega, dRMSKdomega)
      else
        if (allocated(dRMSKdomega)) deallocate(dRMSKdomega)
      end if
    if (allocated(ctx%darea_coildomega)) then
        call move_alloc(ctx%darea_coildomega, darea_coildomega)
      else
        if (allocated(darea_coildomega)) deallocate(darea_coildomega)
      end if
    if (allocated(ctx%omega_coil)) then
        call move_alloc(ctx%omega_coil, omega_coil)
      else
        if (allocated(omega_coil)) deallocate(omega_coil)
      end if
    if (allocated(ctx%xm_sensitivity)) then
        call move_alloc(ctx%xm_sensitivity, xm_sensitivity)
      else
        if (allocated(xm_sensitivity)) deallocate(xm_sensitivity)
      end if
    if (allocated(ctx%xn_sensitivity)) then
        call move_alloc(ctx%xn_sensitivity, xn_sensitivity)
      else
        if (allocated(xn_sensitivity)) deallocate(xn_sensitivity)
      end if
    if (allocated(ctx%dchi2Bdphi)) then
        call move_alloc(ctx%dchi2Bdphi, dchi2Bdphi)
      else
        if (allocated(dchi2Bdphi)) deallocate(dchi2Bdphi)
      end if
    if (allocated(ctx%dddomega)) then
        call move_alloc(ctx%dddomega, dddomega)
      else
        if (allocated(dddomega)) deallocate(dddomega)
      end if
    if (allocated(ctx%dfxdomega)) then
        call move_alloc(ctx%dfxdomega, dfxdomega)
      else
        if (allocated(dfxdomega)) deallocate(dfxdomega)
      end if
    if (allocated(ctx%dfydomega)) then
        call move_alloc(ctx%dfydomega, dfydomega)
      else
        if (allocated(dfydomega)) deallocate(dfydomega)
      end if
    if (allocated(ctx%dfzdomega)) then
        call move_alloc(ctx%dfzdomega, dfzdomega)
      else
        if (allocated(dfzdomega)) deallocate(dfzdomega)
      end if
    if (allocated(ctx%dnorm_normaldomega)) then
        call move_alloc(ctx%dnorm_normaldomega, dnorm_normaldomega)
      else
        if (allocated(dnorm_normaldomega)) deallocate(dnorm_normaldomega)
      end if
    if (allocated(ctx%dgdomega)) then
        call move_alloc(ctx%dgdomega, dgdomega)
      else
        if (allocated(dgdomega)) deallocate(dgdomega)
      end if
    if (allocated(ctx%dnormxdomega)) then
        call move_alloc(ctx%dnormxdomega, dnormxdomega)
      else
        if (allocated(dnormxdomega)) deallocate(dnormxdomega)
      end if
    if (allocated(ctx%dnormydomega)) then
        call move_alloc(ctx%dnormydomega, dnormydomega)
      else
        if (allocated(dnormydomega)) deallocate(dnormydomega)
      end if
    if (allocated(ctx%dnormzdomega)) then
        call move_alloc(ctx%dnormzdomega, dnormzdomega)
      else
        if (allocated(dnormzdomega)) deallocate(dnormzdomega)
      end if
    if (allocated(ctx%dchi2domega)) then
        call move_alloc(ctx%dchi2domega, dchi2domega)
      else
        if (allocated(dchi2domega)) deallocate(dchi2domega)
      end if
    if (allocated(ctx%dchi2Kdomega)) then
        call move_alloc(ctx%dchi2Kdomega, dchi2Kdomega)
      else
        if (allocated(dchi2Kdomega)) deallocate(dchi2Kdomega)
      end if
    if (allocated(ctx%dchi2Bdomega)) then
        call move_alloc(ctx%dchi2Bdomega, dchi2Bdomega)
      else
        if (allocated(dchi2Bdomega)) deallocate(dchi2Bdomega)
      end if
    if (allocated(ctx%dchi2Kdomega_withoutadjoint)) then
        call move_alloc(ctx%dchi2Kdomega_withoutadjoint, dchi2Kdomega_withoutadjoint)
      else
        if (allocated(dchi2Kdomega_withoutadjoint)) deallocate(dchi2Kdomega_withoutadjoint)
      end if
    if (allocated(ctx%dchi2Bdomega_withoutadjoint)) then
        call move_alloc(ctx%dchi2Bdomega_withoutadjoint, dchi2Bdomega_withoutadjoint)
      else
        if (allocated(dchi2Bdomega_withoutadjoint)) deallocate(dchi2Bdomega_withoutadjoint)
      end if
    if (allocated(ctx%drdomega)) then
        call move_alloc(ctx%drdomega, drdomega)
      else
        if (allocated(drdomega)) deallocate(drdomega)
      end if
    if (allocated(ctx%domegadxdtheta)) then
        call move_alloc(ctx%domegadxdtheta, domegadxdtheta)
      else
        if (allocated(domegadxdtheta)) deallocate(domegadxdtheta)
      end if
    if (allocated(ctx%domegadxdzeta)) then
        call move_alloc(ctx%domegadxdzeta, domegadxdzeta)
      else
        if (allocated(domegadxdzeta)) deallocate(domegadxdzeta)
      end if
    if (allocated(ctx%domegadydtheta)) then
        call move_alloc(ctx%domegadydtheta, domegadydtheta)
      else
        if (allocated(domegadydtheta)) deallocate(domegadydtheta)
      end if
    if (allocated(ctx%domegadydzeta)) then
        call move_alloc(ctx%domegadydzeta, domegadydzeta)
      else
        if (allocated(domegadydzeta)) deallocate(domegadydzeta)
      end if
    if (allocated(ctx%domegadzdtheta)) then
        call move_alloc(ctx%domegadzdtheta, domegadzdtheta)
      else
        if (allocated(domegadzdtheta)) deallocate(domegadzdtheta)
      end if
    if (allocated(ctx%domegadzdzeta)) then
        call move_alloc(ctx%domegadzdzeta, domegadzdzeta)
      else
        if (allocated(domegadzdzeta)) deallocate(domegadzdzeta)
      end if
    if (allocated(ctx%dhdomega)) then
        call move_alloc(ctx%dhdomega, dhdomega)
      else
        if (allocated(dhdomega)) deallocate(dhdomega)
      end if
    if (allocated(ctx%domegadx)) then
        call move_alloc(ctx%domegadx, domegadx)
      else
        if (allocated(domegadx)) deallocate(domegadx)
      end if
    if (allocated(ctx%domegady)) then
        call move_alloc(ctx%domegady, domegady)
      else
        if (allocated(domegady)) deallocate(domegady)
      end if
    if (allocated(ctx%domegadz)) then
        call move_alloc(ctx%domegadz, domegadz)
      else
        if (allocated(domegadz)) deallocate(domegadz)
      end if
    if (allocated(ctx%q_K)) then
        call move_alloc(ctx%q_K, q_K)
      else
        if (allocated(q_K)) deallocate(q_K)
      end if
    if (allocated(ctx%q_B)) then
        call move_alloc(ctx%q_B, q_B)
      else
        if (allocated(q_B)) deallocate(q_B)
      end if
    if (allocated(ctx%dFdomega)) then
        call move_alloc(ctx%dFdomega, dFdomega)
      else
        if (allocated(dFdomega)) deallocate(dFdomega)
      end if
    if (allocated(ctx%dRHS_Bdomega)) then
        call move_alloc(ctx%dRHS_Bdomega, dRHS_Bdomega)
      else
        if (allocated(dRHS_Bdomega)) deallocate(dRHS_Bdomega)
      end if
    if (allocated(ctx%dRHS_Kdomega)) then
        call move_alloc(ctx%dRHS_Kdomega, dRHS_Kdomega)
      else
        if (allocated(dRHS_Kdomega)) deallocate(dRHS_Kdomega)
      end if
    if (allocated(ctx%dmatrix_Kdomega)) then
        call move_alloc(ctx%dmatrix_Kdomega, dmatrix_Kdomega)
      else
        if (allocated(dmatrix_Kdomega)) deallocate(dmatrix_Kdomega)
      end if
    if (allocated(ctx%dmatrix_Bdomega)) then
        call move_alloc(ctx%dmatrix_Bdomega, dmatrix_Bdomega)
      else
        if (allocated(dmatrix_Bdomega)) deallocate(dmatrix_Bdomega)
      end if
    if (allocated(ctx%dvolume_coildomega)) then
        call move_alloc(ctx%dvolume_coildomega, dvolume_coildomega)
      else
        if (allocated(dvolume_coildomega)) deallocate(dvolume_coildomega)
      end if
    if (allocated(ctx%dcoil_plasma_dist_mindomega)) then
        call move_alloc(ctx%dcoil_plasma_dist_mindomega, dcoil_plasma_dist_mindomega)
      else
        if (allocated(dcoil_plasma_dist_mindomega)) deallocate(dcoil_plasma_dist_mindomega)
      end if
  end subroutine regcoil_context_to_module

  subroutine regcoil_context_from_module(ctx)
    type(regcoil_context), intent(inout) :: ctx
    ctx%general_option = general_option
    ctx%verbose = verbose
    ctx%omp_num_threads = omp_num_threads
    ctx%regularization_term_option = regularization_term_option
    ctx%ntheta_plasma = ntheta_plasma
    ctx%nzeta_plasma = nzeta_plasma
    ctx%nzetal_plasma = nzetal_plasma
    ctx%ntheta_coil = ntheta_coil
    ctx%nzeta_coil = nzeta_coil
    ctx%nzetal_coil = nzetal_coil
    ctx%geometry_option_plasma = geometry_option_plasma
    ctx%geometry_option_coil = geometry_option_coil
    ctx%R0_plasma = R0_plasma
    ctx%R0_coil = R0_coil
    ctx%a_plasma = a_plasma
    ctx%a_coil = a_coil
    ctx%separation = separation
    ctx%wout_filename = wout_filename
    ctx%shape_filename_plasma = shape_filename_plasma
    ctx%nescin_filename = nescin_filename
    ctx%nescout_filename = nescout_filename
    ctx%efit_filename = efit_filename
    ctx%output_filename = output_filename
    ctx%dtheta_plasma = dtheta_plasma
    ctx%dzeta_plasma = dzeta_plasma
    ctx%dtheta_coil = dtheta_coil
    ctx%dzeta_coil = dzeta_coil
    ctx%mpol_potential = mpol_potential
    ctx%ntor_potential = ntor_potential
    ctx%mnmax_plasma = mnmax_plasma
    ctx%mnmax_coil = mnmax_coil
    ctx%mnmax_potential = mnmax_potential
    ctx%num_basis_functions = num_basis_functions
    ctx%nfp = nfp
    ctx%lasym = lasym
    ctx%max_mpol_coil = max_mpol_coil
    ctx%max_ntor_coil = max_ntor_coil
    ctx%mpol_coil_filter = mpol_coil_filter
    ctx%ntor_coil_filter = ntor_coil_filter
    ctx%save_level = save_level
    ctx%nfp_imposed = nfp_imposed
    ctx%symmetry_option = symmetry_option
    ctx%total_time = total_time
    ctx%efit_num_modes = efit_num_modes
    ctx%efit_psiN = efit_psiN
    ctx%constant_arclength_tolerance = constant_arclength_tolerance
    ctx%mpol_transform_refinement = mpol_transform_refinement
    ctx%ntor_transform_refinement = ntor_transform_refinement
    ctx%area_plasma = area_plasma
    ctx%area_coil = area_coil
    ctx%volume_plasma = volume_plasma
    ctx%volume_coil = volume_coil
    ctx%net_poloidal_current_Amperes = net_poloidal_current_Amperes
    ctx%net_toroidal_current_Amperes = net_toroidal_current_Amperes
    ctx%load_bnorm = load_bnorm
    ctx%bnorm_filename = bnorm_filename
    ctx%curpol = curpol
    ctx%nbf = nbf
    ctx%nlambda = nlambda
    ctx%lambda_min = lambda_min
    ctx%lambda_max = lambda_max
    ctx%LAPACK_INFO = LAPACK_INFO
    ctx%LAPACK_LWORK = LAPACK_LWORK
    ctx%target_value = target_value
    ctx%lambda_search_tolerance = lambda_search_tolerance
    ctx%exit_code = exit_code
    ctx%chi2_B_target = chi2_B_target
    ctx%fixed_norm_sensitivity_option = fixed_norm_sensitivity_option
    ctx%sensitivity_option = sensitivity_option
    ctx%sensitivity_symmetry_option = sensitivity_symmetry_option
    ctx%nmax_sensitivity = nmax_sensitivity
    ctx%mmax_sensitivity = mmax_sensitivity
    ctx%target_option_p = target_option_p
    ctx%coil_plasma_dist_lse_p = coil_plasma_dist_lse_p
    ctx%mnmax_sensitivity = mnmax_sensitivity
    ctx%nomega_coil = nomega_coil
    ctx%coil_plasma_dist_min = coil_plasma_dist_min
    ctx%coil_plasma_dist_max = coil_plasma_dist_max
    ctx%coil_plasma_dist_min_lse = coil_plasma_dist_min_lse
    ctx%coil_plasma_dist_max_lse = coil_plasma_dist_max_lse
    ctx%target_option = target_option
    if (allocated(theta_plasma)) then
        call move_alloc(theta_plasma, ctx%theta_plasma)
      else
        if (allocated(ctx%theta_plasma)) deallocate(ctx%theta_plasma)
      end if
    if (allocated(zeta_plasma)) then
        call move_alloc(zeta_plasma, ctx%zeta_plasma)
      else
        if (allocated(ctx%zeta_plasma)) deallocate(ctx%zeta_plasma)
      end if
    if (allocated(zetal_plasma)) then
        call move_alloc(zetal_plasma, ctx%zetal_plasma)
      else
        if (allocated(ctx%zetal_plasma)) deallocate(ctx%zetal_plasma)
      end if
    if (allocated(r_plasma)) then
        call move_alloc(r_plasma, ctx%r_plasma)
      else
        if (allocated(ctx%r_plasma)) deallocate(ctx%r_plasma)
      end if
    if (allocated(drdtheta_plasma)) then
        call move_alloc(drdtheta_plasma, ctx%drdtheta_plasma)
      else
        if (allocated(ctx%drdtheta_plasma)) deallocate(ctx%drdtheta_plasma)
      end if
    if (allocated(drdzeta_plasma)) then
        call move_alloc(drdzeta_plasma, ctx%drdzeta_plasma)
      else
        if (allocated(ctx%drdzeta_plasma)) deallocate(ctx%drdzeta_plasma)
      end if
    if (allocated(normal_plasma)) then
        call move_alloc(normal_plasma, ctx%normal_plasma)
      else
        if (allocated(ctx%normal_plasma)) deallocate(ctx%normal_plasma)
      end if
    if (allocated(g)) then
        call move_alloc(g, ctx%g)
      else
        if (allocated(ctx%g)) deallocate(ctx%g)
      end if
    if (allocated(f_x)) then
        call move_alloc(f_x, ctx%f_x)
      else
        if (allocated(ctx%f_x)) deallocate(ctx%f_x)
      end if
    if (allocated(f_y)) then
        call move_alloc(f_y, ctx%f_y)
      else
        if (allocated(ctx%f_y)) deallocate(ctx%f_y)
      end if
    if (allocated(f_z)) then
        call move_alloc(f_z, ctx%f_z)
      else
        if (allocated(ctx%f_z)) deallocate(ctx%f_z)
      end if
    if (allocated(f_Laplace_Beltrami)) then
        call move_alloc(f_Laplace_Beltrami, ctx%f_Laplace_Beltrami)
      else
        if (allocated(ctx%f_Laplace_Beltrami)) deallocate(ctx%f_Laplace_Beltrami)
      end if
    if (allocated(h)) then
        call move_alloc(h, ctx%h)
      else
        if (allocated(ctx%h)) deallocate(ctx%h)
      end if
    if (allocated(d_x)) then
        call move_alloc(d_x, ctx%d_x)
      else
        if (allocated(ctx%d_x)) deallocate(ctx%d_x)
      end if
    if (allocated(d_y)) then
        call move_alloc(d_y, ctx%d_y)
      else
        if (allocated(ctx%d_y)) deallocate(ctx%d_y)
      end if
    if (allocated(d_z)) then
        call move_alloc(d_z, ctx%d_z)
      else
        if (allocated(ctx%d_z)) deallocate(ctx%d_z)
      end if
    if (allocated(d_Laplace_Beltrami)) then
        call move_alloc(d_Laplace_Beltrami, ctx%d_Laplace_Beltrami)
      else
        if (allocated(ctx%d_Laplace_Beltrami)) deallocate(ctx%d_Laplace_Beltrami)
      end if
    if (allocated(Bnormal_from_plasma_current)) then
        call move_alloc(Bnormal_from_plasma_current, ctx%Bnormal_from_plasma_current)
      else
        if (allocated(ctx%Bnormal_from_plasma_current)) deallocate(ctx%Bnormal_from_plasma_current)
      end if
    if (allocated(Bnormal_from_net_coil_currents)) then
        call move_alloc(Bnormal_from_net_coil_currents, ctx%Bnormal_from_net_coil_currents)
      else
        if (allocated(ctx%Bnormal_from_net_coil_currents)) deallocate(ctx%Bnormal_from_net_coil_currents)
      end if
    if (allocated(matrix_B)) then
        call move_alloc(matrix_B, ctx%matrix_B)
      else
        if (allocated(ctx%matrix_B)) deallocate(ctx%matrix_B)
      end if
    if (allocated(matrix_regularization)) then
        call move_alloc(matrix_regularization, ctx%matrix_regularization)
      else
        if (allocated(ctx%matrix_regularization)) deallocate(ctx%matrix_regularization)
      end if
    if (allocated(inductance)) then
        call move_alloc(inductance, ctx%inductance)
      else
        if (allocated(ctx%inductance)) deallocate(ctx%inductance)
      end if
    if (allocated(single_valued_current_potential_mn)) then
        call move_alloc(single_valued_current_potential_mn, ctx%single_valued_current_potential_mn)
      else
        if (allocated(ctx%single_valued_current_potential_mn)) deallocate(ctx%single_valued_current_potential_mn)
      end if
    if (allocated(single_valued_current_potential_thetazeta)) then
        call move_alloc(single_valued_current_potential_thetazeta, ctx%single_valued_current_potential_thetazeta)
      else
        if (allocated(ctx%single_valued_current_potential_thetazeta)) deallocate(ctx%single_valued_current_potential_thetazeta)
      end if
    if (allocated(current_potential)) then
        call move_alloc(current_potential, ctx%current_potential)
      else
        if (allocated(ctx%current_potential)) deallocate(ctx%current_potential)
      end if
    if (allocated(RHS_B)) then
        call move_alloc(RHS_B, ctx%RHS_B)
      else
        if (allocated(ctx%RHS_B)) deallocate(ctx%RHS_B)
      end if
    if (allocated(RHS_regularization)) then
        call move_alloc(RHS_regularization, ctx%RHS_regularization)
      else
        if (allocated(ctx%RHS_regularization)) deallocate(ctx%RHS_regularization)
      end if
    if (allocated(Bnormal_total)) then
        call move_alloc(Bnormal_total, ctx%Bnormal_total)
      else
        if (allocated(ctx%Bnormal_total)) deallocate(ctx%Bnormal_total)
      end if
    if (allocated(K2)) then
        call move_alloc(K2, ctx%K2)
      else
        if (allocated(ctx%K2)) deallocate(ctx%K2)
      end if
    if (allocated(Laplace_Beltrami2)) then
        call move_alloc(Laplace_Beltrami2, ctx%Laplace_Beltrami2)
      else
        if (allocated(ctx%Laplace_Beltrami2)) deallocate(ctx%Laplace_Beltrami2)
      end if
    if (allocated(chi2_B)) then
        call move_alloc(chi2_B, ctx%chi2_B)
      else
        if (allocated(ctx%chi2_B)) deallocate(ctx%chi2_B)
      end if
    if (allocated(chi2_K)) then
        call move_alloc(chi2_K, ctx%chi2_K)
      else
        if (allocated(ctx%chi2_K)) deallocate(ctx%chi2_K)
      end if
    if (allocated(max_Bnormal)) then
        call move_alloc(max_Bnormal, ctx%max_Bnormal)
      else
        if (allocated(ctx%max_Bnormal)) deallocate(ctx%max_Bnormal)
      end if
    if (allocated(max_K)) then
        call move_alloc(max_K, ctx%max_K)
      else
        if (allocated(ctx%max_K)) deallocate(ctx%max_K)
      end if
    if (allocated(chi2_Laplace_Beltrami)) then
        call move_alloc(chi2_Laplace_Beltrami, ctx%chi2_Laplace_Beltrami)
      else
        if (allocated(ctx%chi2_Laplace_Beltrami)) deallocate(ctx%chi2_Laplace_Beltrami)
      end if
    if (allocated(lp_norm_K)) then
        call move_alloc(lp_norm_K, ctx%lp_norm_K)
      else
        if (allocated(ctx%lp_norm_K)) deallocate(ctx%lp_norm_K)
      end if
    if (allocated(max_K_lse)) then
        call move_alloc(max_K_lse, ctx%max_K_lse)
      else
        if (allocated(ctx%max_K_lse)) deallocate(ctx%max_K_lse)
      end if
    if (allocated(theta_coil)) then
        call move_alloc(theta_coil, ctx%theta_coil)
      else
        if (allocated(ctx%theta_coil)) deallocate(ctx%theta_coil)
      end if
    if (allocated(zeta_coil)) then
        call move_alloc(zeta_coil, ctx%zeta_coil)
      else
        if (allocated(ctx%zeta_coil)) deallocate(ctx%zeta_coil)
      end if
    if (allocated(zetal_coil)) then
        call move_alloc(zetal_coil, ctx%zetal_coil)
      else
        if (allocated(ctx%zetal_coil)) deallocate(ctx%zetal_coil)
      end if
    if (allocated(r_coil)) then
        call move_alloc(r_coil, ctx%r_coil)
      else
        if (allocated(ctx%r_coil)) deallocate(ctx%r_coil)
      end if
    if (allocated(drdtheta_coil)) then
        call move_alloc(drdtheta_coil, ctx%drdtheta_coil)
      else
        if (allocated(ctx%drdtheta_coil)) deallocate(ctx%drdtheta_coil)
      end if
    if (allocated(drdzeta_coil)) then
        call move_alloc(drdzeta_coil, ctx%drdzeta_coil)
      else
        if (allocated(ctx%drdzeta_coil)) deallocate(ctx%drdzeta_coil)
      end if
    if (allocated(normal_coil)) then
        call move_alloc(normal_coil, ctx%normal_coil)
      else
        if (allocated(ctx%normal_coil)) deallocate(ctx%normal_coil)
      end if
    if (allocated(d2rdtheta2_coil)) then
        call move_alloc(d2rdtheta2_coil, ctx%d2rdtheta2_coil)
      else
        if (allocated(ctx%d2rdtheta2_coil)) deallocate(ctx%d2rdtheta2_coil)
      end if
    if (allocated(d2rdthetadzeta_coil)) then
        call move_alloc(d2rdthetadzeta_coil, ctx%d2rdthetadzeta_coil)
      else
        if (allocated(ctx%d2rdthetadzeta_coil)) deallocate(ctx%d2rdthetadzeta_coil)
      end if
    if (allocated(d2rdzeta2_coil)) then
        call move_alloc(d2rdzeta2_coil, ctx%d2rdzeta2_coil)
      else
        if (allocated(ctx%d2rdzeta2_coil)) deallocate(ctx%d2rdzeta2_coil)
      end if
    if (allocated(norm_normal_plasma)) then
        call move_alloc(norm_normal_plasma, ctx%norm_normal_plasma)
      else
        if (allocated(ctx%norm_normal_plasma)) deallocate(ctx%norm_normal_plasma)
      end if
    if (allocated(norm_normal_coil)) then
        call move_alloc(norm_normal_coil, ctx%norm_normal_coil)
      else
        if (allocated(ctx%norm_normal_coil)) deallocate(ctx%norm_normal_coil)
      end if
    if (allocated(basis_functions)) then
        call move_alloc(basis_functions, ctx%basis_functions)
      else
        if (allocated(ctx%basis_functions)) deallocate(ctx%basis_functions)
      end if
    if (allocated(xm_plasma)) then
        call move_alloc(xm_plasma, ctx%xm_plasma)
      else
        if (allocated(ctx%xm_plasma)) deallocate(ctx%xm_plasma)
      end if
    if (allocated(xn_plasma)) then
        call move_alloc(xn_plasma, ctx%xn_plasma)
      else
        if (allocated(ctx%xn_plasma)) deallocate(ctx%xn_plasma)
      end if
    if (allocated(xm_coil)) then
        call move_alloc(xm_coil, ctx%xm_coil)
      else
        if (allocated(ctx%xm_coil)) deallocate(ctx%xm_coil)
      end if
    if (allocated(xn_coil)) then
        call move_alloc(xn_coil, ctx%xn_coil)
      else
        if (allocated(ctx%xn_coil)) deallocate(ctx%xn_coil)
      end if
    if (allocated(xm_potential)) then
        call move_alloc(xm_potential, ctx%xm_potential)
      else
        if (allocated(ctx%xm_potential)) deallocate(ctx%xm_potential)
      end if
    if (allocated(xn_potential)) then
        call move_alloc(xn_potential, ctx%xn_potential)
      else
        if (allocated(ctx%xn_potential)) deallocate(ctx%xn_potential)
      end if
    if (allocated(rmns_plasma)) then
        call move_alloc(rmns_plasma, ctx%rmns_plasma)
      else
        if (allocated(ctx%rmns_plasma)) deallocate(ctx%rmns_plasma)
      end if
    if (allocated(zmnc_plasma)) then
        call move_alloc(zmnc_plasma, ctx%zmnc_plasma)
      else
        if (allocated(ctx%zmnc_plasma)) deallocate(ctx%zmnc_plasma)
      end if
    if (allocated(rmnc_plasma)) then
        call move_alloc(rmnc_plasma, ctx%rmnc_plasma)
      else
        if (allocated(ctx%rmnc_plasma)) deallocate(ctx%rmnc_plasma)
      end if
    if (allocated(zmns_plasma)) then
        call move_alloc(zmns_plasma, ctx%zmns_plasma)
      else
        if (allocated(ctx%zmns_plasma)) deallocate(ctx%zmns_plasma)
      end if
    if (allocated(rmns_coil)) then
        call move_alloc(rmns_coil, ctx%rmns_coil)
      else
        if (allocated(ctx%rmns_coil)) deallocate(ctx%rmns_coil)
      end if
    if (allocated(zmnc_coil)) then
        call move_alloc(zmnc_coil, ctx%zmnc_coil)
      else
        if (allocated(ctx%zmnc_coil)) deallocate(ctx%zmnc_coil)
      end if
    if (allocated(rmnc_coil)) then
        call move_alloc(rmnc_coil, ctx%rmnc_coil)
      else
        if (allocated(ctx%rmnc_coil)) deallocate(ctx%rmnc_coil)
      end if
    if (allocated(zmns_coil)) then
        call move_alloc(zmns_coil, ctx%zmns_coil)
      else
        if (allocated(ctx%zmns_coil)) deallocate(ctx%zmns_coil)
      end if
    if (allocated(bfn)) then
        call move_alloc(bfn, ctx%bfn)
      else
        if (allocated(ctx%bfn)) deallocate(ctx%bfn)
      end if
    if (allocated(bfm)) then
        call move_alloc(bfm, ctx%bfm)
      else
        if (allocated(ctx%bfm)) deallocate(ctx%bfm)
      end if
    if (allocated(bfs)) then
        call move_alloc(bfs, ctx%bfs)
      else
        if (allocated(ctx%bfs)) deallocate(ctx%bfs)
      end if
    if (allocated(bfc)) then
        call move_alloc(bfc, ctx%bfc)
      else
        if (allocated(ctx%bfc)) deallocate(ctx%bfc)
      end if
    if (allocated(lambda)) then
        call move_alloc(lambda, ctx%lambda)
      else
        if (allocated(ctx%lambda)) deallocate(ctx%lambda)
      end if
    if (allocated(matrix)) then
        call move_alloc(matrix, ctx%matrix)
      else
        if (allocated(ctx%matrix)) deallocate(ctx%matrix)
      end if
    if (allocated(this_current_potential)) then
        call move_alloc(this_current_potential, ctx%this_current_potential)
      else
        if (allocated(ctx%this_current_potential)) deallocate(ctx%this_current_potential)
      end if
    if (allocated(RHS)) then
        call move_alloc(RHS, ctx%RHS)
      else
        if (allocated(ctx%RHS)) deallocate(ctx%RHS)
      end if
    if (allocated(solution)) then
        call move_alloc(solution, ctx%solution)
      else
        if (allocated(ctx%solution)) deallocate(ctx%solution)
      end if
    if (allocated(KDifference_x)) then
        call move_alloc(KDifference_x, ctx%KDifference_x)
      else
        if (allocated(ctx%KDifference_x)) deallocate(ctx%KDifference_x)
      end if
    if (allocated(KDifference_y)) then
        call move_alloc(KDifference_y, ctx%KDifference_y)
      else
        if (allocated(ctx%KDifference_y)) deallocate(ctx%KDifference_y)
      end if
    if (allocated(KDifference_z)) then
        call move_alloc(KDifference_z, ctx%KDifference_z)
      else
        if (allocated(ctx%KDifference_z)) deallocate(ctx%KDifference_z)
      end if
    if (allocated(KDifference_Laplace_Beltrami)) then
        call move_alloc(KDifference_Laplace_Beltrami, ctx%KDifference_Laplace_Beltrami)
      else
        if (allocated(ctx%KDifference_Laplace_Beltrami)) deallocate(ctx%KDifference_Laplace_Beltrami)
      end if
    if (allocated(this_K2_times_N)) then
        call move_alloc(this_K2_times_N, ctx%this_K2_times_N)
      else
        if (allocated(ctx%this_K2_times_N)) deallocate(ctx%this_K2_times_N)
      end if
    if (allocated(this_Laplace_Beltrami2_times_N)) then
        call move_alloc(this_Laplace_Beltrami2_times_N, ctx%this_Laplace_Beltrami2_times_N)
      else
        if (allocated(ctx%this_Laplace_Beltrami2_times_N)) deallocate(ctx%this_Laplace_Beltrami2_times_N)
      end if
    if (allocated(LAPACK_WORK)) then
        call move_alloc(LAPACK_WORK, ctx%LAPACK_WORK)
      else
        if (allocated(ctx%LAPACK_WORK)) deallocate(ctx%LAPACK_WORK)
      end if
    if (allocated(LAPACK_IPIV)) then
        call move_alloc(LAPACK_IPIV, ctx%LAPACK_IPIV)
      else
        if (allocated(ctx%LAPACK_IPIV)) deallocate(ctx%LAPACK_IPIV)
      end if
    if (allocated(L_p_norm_with_area)) then
        call move_alloc(L_p_norm_with_area, ctx%L_p_norm_with_area)
      else
        if (allocated(ctx%L_p_norm_with_area)) deallocate(ctx%L_p_norm_with_area)
      end if
    if (allocated(dRMSKdomega)) then
        call move_alloc(dRMSKdomega, ctx%dRMSKdomega)
      else
        if (allocated(ctx%dRMSKdomega)) deallocate(ctx%dRMSKdomega)
      end if
    if (allocated(darea_coildomega)) then
        call move_alloc(darea_coildomega, ctx%darea_coildomega)
      else
        if (allocated(ctx%darea_coildomega)) deallocate(ctx%darea_coildomega)
      end if
    if (allocated(omega_coil)) then
        call move_alloc(omega_coil, ctx%omega_coil)
      else
        if (allocated(ctx%omega_coil)) deallocate(ctx%omega_coil)
      end if
    if (allocated(xm_sensitivity)) then
        call move_alloc(xm_sensitivity, ctx%xm_sensitivity)
      else
        if (allocated(ctx%xm_sensitivity)) deallocate(ctx%xm_sensitivity)
      end if
    if (allocated(xn_sensitivity)) then
        call move_alloc(xn_sensitivity, ctx%xn_sensitivity)
      else
        if (allocated(ctx%xn_sensitivity)) deallocate(ctx%xn_sensitivity)
      end if
    if (allocated(dchi2Bdphi)) then
        call move_alloc(dchi2Bdphi, ctx%dchi2Bdphi)
      else
        if (allocated(ctx%dchi2Bdphi)) deallocate(ctx%dchi2Bdphi)
      end if
    if (allocated(dddomega)) then
        call move_alloc(dddomega, ctx%dddomega)
      else
        if (allocated(ctx%dddomega)) deallocate(ctx%dddomega)
      end if
    if (allocated(dfxdomega)) then
        call move_alloc(dfxdomega, ctx%dfxdomega)
      else
        if (allocated(ctx%dfxdomega)) deallocate(ctx%dfxdomega)
      end if
    if (allocated(dfydomega)) then
        call move_alloc(dfydomega, ctx%dfydomega)
      else
        if (allocated(ctx%dfydomega)) deallocate(ctx%dfydomega)
      end if
    if (allocated(dfzdomega)) then
        call move_alloc(dfzdomega, ctx%dfzdomega)
      else
        if (allocated(ctx%dfzdomega)) deallocate(ctx%dfzdomega)
      end if
    if (allocated(dnorm_normaldomega)) then
        call move_alloc(dnorm_normaldomega, ctx%dnorm_normaldomega)
      else
        if (allocated(ctx%dnorm_normaldomega)) deallocate(ctx%dnorm_normaldomega)
      end if
    if (allocated(dgdomega)) then
        call move_alloc(dgdomega, ctx%dgdomega)
      else
        if (allocated(ctx%dgdomega)) deallocate(ctx%dgdomega)
      end if
    if (allocated(dnormxdomega)) then
        call move_alloc(dnormxdomega, ctx%dnormxdomega)
      else
        if (allocated(ctx%dnormxdomega)) deallocate(ctx%dnormxdomega)
      end if
    if (allocated(dnormydomega)) then
        call move_alloc(dnormydomega, ctx%dnormydomega)
      else
        if (allocated(ctx%dnormydomega)) deallocate(ctx%dnormydomega)
      end if
    if (allocated(dnormzdomega)) then
        call move_alloc(dnormzdomega, ctx%dnormzdomega)
      else
        if (allocated(ctx%dnormzdomega)) deallocate(ctx%dnormzdomega)
      end if
    if (allocated(dchi2domega)) then
        call move_alloc(dchi2domega, ctx%dchi2domega)
      else
        if (allocated(ctx%dchi2domega)) deallocate(ctx%dchi2domega)
      end if
    if (allocated(dchi2Kdomega)) then
        call move_alloc(dchi2Kdomega, ctx%dchi2Kdomega)
      else
        if (allocated(ctx%dchi2Kdomega)) deallocate(ctx%dchi2Kdomega)
      end if
    if (allocated(dchi2Bdomega)) then
        call move_alloc(dchi2Bdomega, ctx%dchi2Bdomega)
      else
        if (allocated(ctx%dchi2Bdomega)) deallocate(ctx%dchi2Bdomega)
      end if
    if (allocated(dchi2Kdomega_withoutadjoint)) then
        call move_alloc(dchi2Kdomega_withoutadjoint, ctx%dchi2Kdomega_withoutadjoint)
      else
        if (allocated(ctx%dchi2Kdomega_withoutadjoint)) deallocate(ctx%dchi2Kdomega_withoutadjoint)
      end if
    if (allocated(dchi2Bdomega_withoutadjoint)) then
        call move_alloc(dchi2Bdomega_withoutadjoint, ctx%dchi2Bdomega_withoutadjoint)
      else
        if (allocated(ctx%dchi2Bdomega_withoutadjoint)) deallocate(ctx%dchi2Bdomega_withoutadjoint)
      end if
    if (allocated(drdomega)) then
        call move_alloc(drdomega, ctx%drdomega)
      else
        if (allocated(ctx%drdomega)) deallocate(ctx%drdomega)
      end if
    if (allocated(domegadxdtheta)) then
        call move_alloc(domegadxdtheta, ctx%domegadxdtheta)
      else
        if (allocated(ctx%domegadxdtheta)) deallocate(ctx%domegadxdtheta)
      end if
    if (allocated(domegadxdzeta)) then
        call move_alloc(domegadxdzeta, ctx%domegadxdzeta)
      else
        if (allocated(ctx%domegadxdzeta)) deallocate(ctx%domegadxdzeta)
      end if
    if (allocated(domegadydtheta)) then
        call move_alloc(domegadydtheta, ctx%domegadydtheta)
      else
        if (allocated(ctx%domegadydtheta)) deallocate(ctx%domegadydtheta)
      end if
    if (allocated(domegadydzeta)) then
        call move_alloc(domegadydzeta, ctx%domegadydzeta)
      else
        if (allocated(ctx%domegadydzeta)) deallocate(ctx%domegadydzeta)
      end if
    if (allocated(domegadzdtheta)) then
        call move_alloc(domegadzdtheta, ctx%domegadzdtheta)
      else
        if (allocated(ctx%domegadzdtheta)) deallocate(ctx%domegadzdtheta)
      end if
    if (allocated(domegadzdzeta)) then
        call move_alloc(domegadzdzeta, ctx%domegadzdzeta)
      else
        if (allocated(ctx%domegadzdzeta)) deallocate(ctx%domegadzdzeta)
      end if
    if (allocated(dhdomega)) then
        call move_alloc(dhdomega, ctx%dhdomega)
      else
        if (allocated(ctx%dhdomega)) deallocate(ctx%dhdomega)
      end if
    if (allocated(domegadx)) then
        call move_alloc(domegadx, ctx%domegadx)
      else
        if (allocated(ctx%domegadx)) deallocate(ctx%domegadx)
      end if
    if (allocated(domegady)) then
        call move_alloc(domegady, ctx%domegady)
      else
        if (allocated(ctx%domegady)) deallocate(ctx%domegady)
      end if
    if (allocated(domegadz)) then
        call move_alloc(domegadz, ctx%domegadz)
      else
        if (allocated(ctx%domegadz)) deallocate(ctx%domegadz)
      end if
    if (allocated(q_K)) then
        call move_alloc(q_K, ctx%q_K)
      else
        if (allocated(ctx%q_K)) deallocate(ctx%q_K)
      end if
    if (allocated(q_B)) then
        call move_alloc(q_B, ctx%q_B)
      else
        if (allocated(ctx%q_B)) deallocate(ctx%q_B)
      end if
    if (allocated(dFdomega)) then
        call move_alloc(dFdomega, ctx%dFdomega)
      else
        if (allocated(ctx%dFdomega)) deallocate(ctx%dFdomega)
      end if
    if (allocated(dRHS_Bdomega)) then
        call move_alloc(dRHS_Bdomega, ctx%dRHS_Bdomega)
      else
        if (allocated(ctx%dRHS_Bdomega)) deallocate(ctx%dRHS_Bdomega)
      end if
    if (allocated(dRHS_Kdomega)) then
        call move_alloc(dRHS_Kdomega, ctx%dRHS_Kdomega)
      else
        if (allocated(ctx%dRHS_Kdomega)) deallocate(ctx%dRHS_Kdomega)
      end if
    if (allocated(dmatrix_Kdomega)) then
        call move_alloc(dmatrix_Kdomega, ctx%dmatrix_Kdomega)
      else
        if (allocated(ctx%dmatrix_Kdomega)) deallocate(ctx%dmatrix_Kdomega)
      end if
    if (allocated(dmatrix_Bdomega)) then
        call move_alloc(dmatrix_Bdomega, ctx%dmatrix_Bdomega)
      else
        if (allocated(ctx%dmatrix_Bdomega)) deallocate(ctx%dmatrix_Bdomega)
      end if
    if (allocated(dvolume_coildomega)) then
        call move_alloc(dvolume_coildomega, ctx%dvolume_coildomega)
      else
        if (allocated(ctx%dvolume_coildomega)) deallocate(ctx%dvolume_coildomega)
      end if
    if (allocated(dcoil_plasma_dist_mindomega)) then
        call move_alloc(dcoil_plasma_dist_mindomega, ctx%dcoil_plasma_dist_mindomega)
      else
        if (allocated(ctx%dcoil_plasma_dist_mindomega)) deallocate(ctx%dcoil_plasma_dist_mindomega)
      end if
  end subroutine regcoil_context_from_module

  subroutine regcoil_read_input_file(ctx, filename)
    type(regcoil_context), intent(inout) :: ctx
    character(len=*), intent(in) :: filename
    integer :: fileUnit, ios
    call regcoil_context_to_module(ctx)
    if (len_trim(filename) >= 11 .and. filename(1:11) == "regcoil_in.") then
      output_filename = "regcoil_out" // trim(filename(11:)) // ".nc"
    else
      output_filename = "regcoil_out.nc"
    end if
    fileUnit = 11
    open(unit=fileUnit, file=filename, action="read", status="old", iostat=ios)
    if (ios /= 0) stop "Error opening input file"
    read(fileUnit, nml=regcoil_nml, iostat=ios)
    if (ios /= 0) stop "Error reading regcoil_nml"
    close(unit=fileUnit)
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_read_input_file

  subroutine regcoil_set_bnormal(ctx, bnorm)
    type(regcoil_context), intent(inout) :: ctx
    real(dp), intent(in) :: bnorm(:,:)
    call regcoil_context_to_module(ctx)
    load_bnorm = .false.
    if (allocated(Bnormal_from_plasma_current)) deallocate(Bnormal_from_plasma_current)
    allocate(Bnormal_from_plasma_current(size(bnorm,1), size(bnorm,2)))
    Bnormal_from_plasma_current = bnorm
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_set_bnormal

  subroutine regcoil_set_omp_num_threads(ctx, nthreads)
    type(regcoil_context), intent(inout) :: ctx
    integer, intent(in) :: nthreads
    call regcoil_context_to_module(ctx)
    omp_num_threads = nthreads
    if (omp_num_threads > 0) call omp_set_num_threads(omp_num_threads)
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_set_omp_num_threads

  subroutine regcoil_set_plasma_fourier(ctx, xm, xn, rmnc, zmns, rmns, zmnc, nfp_in, lasym_in)
    type(regcoil_context), intent(inout) :: ctx
    integer, intent(in) :: xm(:), xn(:)
    real(dp), intent(in) :: rmnc(:), zmns(:)
    real(dp), intent(in) :: rmns(:), zmnc(:)
    integer, intent(in) :: nfp_in
    logical, intent(in) :: lasym_in
    integer :: n
    call regcoil_context_to_module(ctx)
    n = size(xm)
    mnmax_plasma = n
    if (allocated(xm_plasma)) deallocate(xm_plasma)
    if (allocated(xn_plasma)) deallocate(xn_plasma)
    if (allocated(rmnc_plasma)) deallocate(rmnc_plasma)
    if (allocated(zmns_plasma)) deallocate(zmns_plasma)
    if (allocated(rmns_plasma)) deallocate(rmns_plasma)
    if (allocated(zmnc_plasma)) deallocate(zmnc_plasma)
    allocate(xm_plasma(n), xn_plasma(n), rmnc_plasma(n), zmns_plasma(n), rmns_plasma(n), zmnc_plasma(n))
    xm_plasma = xm
    xn_plasma = xn
    rmnc_plasma = rmnc
    zmns_plasma = zmns
    rmns_plasma = rmns
    zmnc_plasma = zmnc
    nfp = nfp_in
    lasym = lasym_in
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_set_plasma_fourier

  subroutine regcoil_set_vmec_wout(ctx, xm, xn, rmnc_vmec, zmns_vmec, rmns_vmec, zmnc_vmec, ns_vmec, &
                                  nfp_vmec, lasym_vmec, rmajor_vmec, bvco_vmec, bsubvmnc_vmec, vmec_surface_option)
    use stel_constants, only: mu0, pi
    type(regcoil_context), intent(inout) :: ctx
    integer, intent(in) :: xm(:), xn(:)
    real(dp), intent(in) :: rmnc_vmec(:,:), zmns_vmec(:,:)
    real(dp), intent(in) :: rmns_vmec(:,:), zmnc_vmec(:,:)
    integer, intent(in) :: ns_vmec, nfp_vmec
    logical, intent(in) :: lasym_vmec
    real(dp), intent(in) :: rmajor_vmec
    real(dp), intent(in) :: bvco_vmec(:)
    real(dp), intent(in) :: bsubvmnc_vmec(:,:)
    integer, intent(in) :: vmec_surface_option
    integer :: n
    real(dp) :: weight1, weight2

    if (ns_vmec < 2) stop "regcoil_set_vmec_wout: ns must be >= 2"
    call regcoil_context_to_module(ctx)

    n = size(xm)
    mnmax_plasma = n
    if (allocated(xm_plasma)) deallocate(xm_plasma)
    if (allocated(xn_plasma)) deallocate(xn_plasma)
    if (allocated(rmnc_plasma)) deallocate(rmnc_plasma)
    if (allocated(zmns_plasma)) deallocate(zmns_plasma)
    if (allocated(rmns_plasma)) deallocate(rmns_plasma)
    if (allocated(zmnc_plasma)) deallocate(zmnc_plasma)
    allocate(xm_plasma(n), xn_plasma(n), rmnc_plasma(n), zmns_plasma(n), rmns_plasma(n), zmnc_plasma(n))

    select case (vmec_surface_option)
    case (2)
       weight1 = 0.0_dp
       weight2 = 1.0_dp
    case (3)
       weight1 = 0.5_dp
       weight2 = 0.5_dp
    case default
       stop "regcoil_set_vmec_wout: vmec_surface_option must be 2 or 3"
    end select

    xm_plasma = xm
    xn_plasma = xn
    rmnc_plasma = rmnc_vmec(:,ns_vmec-1) * weight1 + rmnc_vmec(:,ns_vmec) * weight2
    zmns_plasma = zmns_vmec(:,ns_vmec-1) * weight1 + zmns_vmec(:,ns_vmec) * weight2
    if (lasym_vmec) then
       rmns_plasma = rmns_vmec(:,ns_vmec-1) * weight1 + rmns_vmec(:,ns_vmec) * weight2
       zmnc_plasma = zmnc_vmec(:,ns_vmec-1) * weight1 + zmnc_vmec(:,ns_vmec) * weight2
    else
       rmns_plasma = 0.0_dp
       zmnc_plasma = 0.0_dp
    end if

    nfp = nfp_vmec
    lasym = lasym_vmec
    R0_plasma = rmajor_vmec

    net_poloidal_current_Amperes = 2*pi/mu0*(1.5_dp*bvco_vmec(ns_vmec) - 0.5_dp*bvco_vmec(ns_vmec-1))
    curpol = (2*pi/nfp)*(1.5_dp*bsubvmnc_vmec(1,ns_vmec) - 0.5_dp*bsubvmnc_vmec(1,ns_vmec-1))

    call regcoil_context_from_module(ctx)
  end subroutine regcoil_set_vmec_wout

  subroutine regcoil_set_coil_fourier(ctx, xm, xn, rmnc, zmns, rmns, zmnc)
    type(regcoil_context), intent(inout) :: ctx
    integer, intent(in) :: xm(:), xn(:)
    real(dp), intent(in) :: rmnc(:), zmns(:)
    real(dp), intent(in) :: rmns(:), zmnc(:)
    integer :: n
    call regcoil_context_to_module(ctx)
    n = size(xm)
    mnmax_coil = n
    if (allocated(xm_coil)) deallocate(xm_coil)
    if (allocated(xn_coil)) deallocate(xn_coil)
    if (allocated(rmnc_coil)) deallocate(rmnc_coil)
    if (allocated(zmns_coil)) deallocate(zmns_coil)
    if (allocated(rmns_coil)) deallocate(rmns_coil)
    if (allocated(zmnc_coil)) deallocate(zmnc_coil)
    allocate(xm_coil(n), xn_coil(n), rmnc_coil(n), zmns_coil(n), rmns_coil(n), zmnc_coil(n))
    xm_coil = xm
    xn_coil = xn
    rmnc_coil = rmnc
    zmns_coil = zmns
    rmns_coil = rmns
    zmnc_coil = zmnc
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_set_coil_fourier

  subroutine regcoil_step_validate(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_to_module(ctx)
    call regcoil_validate_input()
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_step_validate

  subroutine regcoil_step_compute_lambda(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_to_module(ctx)
    call regcoil_compute_lambda()
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_step_compute_lambda

  subroutine regcoil_step_init_plasma(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_to_module(ctx)
    call regcoil_init_plasma()
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_step_init_plasma

  subroutine regcoil_step_init_coil_surface(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_to_module(ctx)
    call regcoil_init_coil_surface()
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_step_init_coil_surface

  subroutine regcoil_step_read_bnorm(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_to_module(ctx)
    call regcoil_read_bnorm()
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_step_read_bnorm

  subroutine regcoil_step_build_matrices(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_to_module(ctx)
    call regcoil_build_matrices()
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_step_build_matrices

  subroutine regcoil_step_prepare_solve(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_to_module(ctx)
    call regcoil_prepare_solve()
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_step_prepare_solve

  subroutine regcoil_step_lambda_scan(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_to_module(ctx)
    call regcoil_lambda_scan()
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_step_lambda_scan

  subroutine regcoil_step_svd_scan(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_to_module(ctx)
    call regcoil_svd_scan()
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_step_svd_scan

  subroutine regcoil_step_auto_regularization_solve(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_to_module(ctx)
    call regcoil_auto_regularization_solve()
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_step_auto_regularization_solve

  subroutine regcoil_step_adjoint_solve(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_to_module(ctx)
    call regcoil_adjoint_solve()
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_step_adjoint_solve

  subroutine regcoil_step_compute_diagnostics_for_nescout_potential(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_to_module(ctx)
    call regcoil_compute_diagnostics_for_nescout_potential()
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_step_compute_diagnostics_for_nescout_potential

  subroutine regcoil_step_fixed_norm_sensitivity(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_to_module(ctx)
    call regcoil_fixed_norm_sensitivity()
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_step_fixed_norm_sensitivity

  subroutine regcoil_step_write_output(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_to_module(ctx)
    call regcoil_write_output()
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_step_write_output

  subroutine regcoil_step_solve(ctx, ilambda)
    type(regcoil_context), intent(inout) :: ctx
    integer, intent(in) :: ilambda
    call regcoil_context_to_module(ctx)
    call regcoil_solve(ilambda)
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_step_solve

  subroutine regcoil_step_diagnostics(ctx, ilambda)
    type(regcoil_context), intent(inout) :: ctx
    integer, intent(in) :: ilambda
    call regcoil_context_to_module(ctx)
    call regcoil_diagnostics(ilambda)
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_step_diagnostics

  subroutine regcoil_run_all(ctx)
    type(regcoil_context), intent(inout) :: ctx
    call regcoil_context_to_module(ctx)
    call regcoil_validate_input()
    call regcoil_compute_lambda()
    call regcoil_init_plasma()
    call regcoil_init_coil_surface()
    call regcoil_read_bnorm()
    if (sensitivity_option > 1) call regcoil_init_sensitivity()
    call regcoil_build_matrices()
    call regcoil_prepare_solve()
    select case (general_option)
    case (1)
      call regcoil_lambda_scan()
      if (sensitivity_option > 1) call regcoil_adjoint_solve()
    case (2)
      call regcoil_compute_diagnostics_for_nescout_potential()
    case (3)
      call regcoil_svd_scan()
    case (4,5)
      call regcoil_auto_regularization_solve()
      if (sensitivity_option > 1 .and. exit_code == 0) call regcoil_adjoint_solve()
    case default
      stop "Invalid general_option"
    end select
    if (fixed_norm_sensitivity_option .and. sensitivity_option > 1 .and. exit_code == 0) then
      call regcoil_fixed_norm_sensitivity()
    end if
    call regcoil_context_from_module(ctx)
  end subroutine regcoil_run_all
end module regcoil_pywrap_mod
