import math

import pytest

from ccr_gr import lag, pulsar
from ccr_gr.constants import DAY, GM_earth, GM_sun, R_earth


def test_coupling_is_einsteins():
    a, b = lag.coupling()
    assert a == pytest.approx(b, rel=1e-12)


@pytest.mark.parametrize("GM,r", [(GM_earth, R_earth), (GM_sun, 1.496e11), (GM_sun * 4.3e6, 1.8e13)])
def test_count_equals_field_limit(GM, r):
    assert lag.lag_count(GM, r) == pytest.approx(lag.lag_field(GM, r), rel=1e-12)


@pytest.mark.parametrize("h", [22.5, 450.0, 1e7])
def test_redshift_first_order_matches_gr(h):
    ccr = lag.redshift_ccr(GM_earth, R_earth, R_earth + h)
    gr = lag.redshift_gr(GM_earth, R_earth, R_earth + h)
    assert ccr == pytest.approx(gr, rel=2e-9)


def test_pound_rebka_size():
    assert lag.redshift_ccr(GM_earth, R_earth, R_earth + 22.5) == pytest.approx(2.46e-15, rel=0.01)


def test_gps_gravitational_offset():
    z = lag.redshift_ccr(GM_earth, R_earth, 2.656175e7)
    assert z * DAY * 1e6 == pytest.approx(45.7, abs=0.2)


def test_hulse_taylor_quadrupole():
    s = pulsar.SYSTEMS["PSR B1913+16"]
    p = pulsar.pbdot_quadrupole(s["Pb_days"], s["e"], s["mp"], s["mc"])
    assert p == pytest.approx(s["gr_published"], rel=2e-4)


def test_double_pulsar_quadrupole():
    s = pulsar.SYSTEMS["PSR J0737-3039A/B"]
    p = pulsar.pbdot_quadrupole(s["Pb_days"], s["e"], s["mp"], s["mc"])
    assert s["pbdot_intrinsic"] / p == pytest.approx(s["ratio"], abs=3 * s["ratio_err"])
