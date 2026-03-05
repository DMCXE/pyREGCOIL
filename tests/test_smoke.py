import numpy as np

from regcoil import RegcoilContext


def test_smoke_geometry_steps():
    ctx = RegcoilContext()
    ctx.set_params(
        ntheta_plasma=8,
        nzeta_plasma=8,
        ntheta_coil=8,
        nzeta_coil=8,
        geometry_option_plasma=0,
        geometry_option_coil=0,
        verbose=False,
    )

    ctx.init_plasma()
    ctx.init_coil_surface()
    ctx.read_bnorm()

    r_plasma = ctx.raw.r_plasma
    r_coil = ctx.raw.r_coil
    bnorm = ctx.raw.bnormal_from_plasma_current

    assert r_plasma.shape == (3, 8, 8)
    assert r_coil.shape == (3, 8, 8)
    assert bnorm.shape == (8, 8)
    assert np.all(np.isfinite(r_plasma))
