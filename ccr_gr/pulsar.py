"""Orbital decay at the quadrupole rate, thesis §28.4.

§28.4: the strain wave removes energy at the rate of the quadrupole formula, which follows from
the linearized field equation (27.3) because the source of a bound concentration is its
conserved stress-energy (Chapter 27). For two point masses on a Keplerian orbit that rate gives
(Peters & Mathews 1963)

  dPb/dt = -(192 pi / 5) (2 pi T_sun / Pb)^(5/3) f(e) m_p m_c / (m_p + m_c)^(1/3),
  f(e) = (1 + 73/24 e^2 + 37/96 e^4) / (1 - e^2)^(7/2),
with masses in solar masses and T_sun = G M_sun / c^3.
"""
from __future__ import annotations

import math

from .constants import DAY, T_sun


def f_e(e: float) -> float:
    return (1 + 73 / 24 * e**2 + 37 / 96 * e**4) / (1 - e**2) ** 3.5


def pbdot_quadrupole(Pb_days: float, e: float, mp: float, mc: float) -> float:
    Pb = Pb_days * DAY
    return (-192 * math.pi / 5 * (2 * math.pi * T_sun / Pb) ** (5 / 3) * f_e(e)
            * mp * mc / (mp + mc) ** (1 / 3))


def cumulative_shift(t_s, Pb_days: float, pbdot: float):
    """Cumulative shift of periastron time (s) after t seconds: (dPb/dt / 2 Pb) t^2."""
    return pbdot / (2 * Pb_days * DAY) * t_s**2


SYSTEMS = {
    # Weisberg & Huang 2016, ApJ 829, 55
    "PSR B1913+16": dict(Pb_days=0.322997448918, e=0.6171340, mp=1.438, mc=1.390,
                         ratio=0.9983, ratio_err=0.0016, start_year=1975.0,
                         gr_published=-2.40263e-12),
    # Kramer et al. 2021, PRX 11, 041050
    "PSR J0737-3039A/B": dict(Pb_days=0.1022515592973, e=0.087777023, mp=1.338185, mc=1.248868,
                              ratio=0.999963, ratio_err=0.000063, start_year=2003.3,
                              pbdot_intrinsic=-1.247752e-12),
}
