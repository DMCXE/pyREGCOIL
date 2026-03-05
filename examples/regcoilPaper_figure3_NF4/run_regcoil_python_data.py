from simsopt.mhd import Vmec
from regcoil import RegcoilContext
import numpy as np
from regcoil import plot_regcoil_output
vmec = Vmec("/Users/dmcxe/Downloads/wout_nfp2_PO_79_38_53_62_92_161_195_209_217_45_92_000_000019.nc")
# vmec = Vmec("/Users/dmcxe/Downloads/playvmec/wout_W7-X_standard_configuration.nc")
# vmec.run()  # Not needed if you already provide a wout file.
vmec = Vmec('/Users/dmcxe/Downloads/OOPS/OOPS/example_simsopt_new/wout_nfp2_PO_81_600_132_143_135_000_000000.nc')
ctx = RegcoilContext()

# Then your normal REGCOIL setup:
ctx.set_params(
    general_option=1,
    nlambda=1,
    lambda_min=1.0e-50,
    lambda_max=1.0,
    ntheta_plasma=64,
    nzeta_plasma=64,
    ntheta_coil=64,
    nzeta_coil=64,
    mpol_potential=24,
    ntor_potential=24,
    geometry_option_coil=5,
    # separation=0.15,
    load_bnorm=False,  # or ctx.set_bnormal(...)
)
ctx.set_omp_num_threads(1)
# Call after set_params so VMEC-derived G/curpol are not overwritten.
ctx.set_vmec_wout(vmec, vmec_surface_option=2)  # 2=full mesh, 3=half mesh
ctx.set_coil_surface_arc(
    separation=0.3,
    mpol=6,
    ntor=6,
    pol_interp=2,
    tor_interp=2,
    lam_tikhonov=1e-5,
    # rule="hull",  # 或 "hull"
    rule='self-intersection',  # 或 "hull"
    apply=True,                # 会调用 init_coil_surface()
)
ctx.validate_inputs()
ctx.compute_lambda()
ctx.build_geometry()
ctx.read_bnorm()  # Allocates Bnormal arrays (zeros if load_bnorm=False).
ctx.assemble_operators()
# ctx.solve(ilambda=1)
# ctx.diagnostics(ilambda=1)
ctx.lambda_scan()  # Solves for all lambda values and stores diagnostics in ctx.raw.

bn_total = ctx.raw.bnormal_total[:, :, -1]
print('shape:', bn_total.shape)
bn_total = np.abs(bn_total)
print('bn_total min, max:', bn_total.min(), bn_total.max())

raw = ctx.raw
# print lambda
def _get(name):
    return getattr(raw, name, getattr(raw, name.lower()))

lam = _get("lambda_")
print("lambda:", lam)

# print keys in raw
print("Keys in ctx.raw:", dir(raw))
print("chi2_b", _get("chi2_b"))

plot_regcoil_output(ctx)
