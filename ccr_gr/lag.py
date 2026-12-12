"""Update lag, thesis §27.6.

D = Delta rho_fin / sigma_LB,  dtau = dtau0 / (1 - D)                     (27.6), (27.7)
Far from a mass, D ~= G M / (r c^2) = N_M l_P / r,  N_M = G M / (c^2 l_P)  (27.9)

Two clocks at r_low < r_high tick at rates proportional to (1 - D). The fractional frequency
difference is Delta nu / nu = (D_low - D_high)/(1 - D_low); to first order D_low - D_high,
which is the general-relativistic weak-field redshift Delta U / c^2.
"""
from __future__ import annotations

import math

from .constants import G, c, l_P


def node_load(GM: float) -> float:
    """N_M = G M / (c^2 l_P): the node-load of a mass (Chapter 23)."""
    return GM / (c**2 * l_P)


def lag_count(GM: float, r: float) -> float:
    """Lattice count of §27.6: N_M spread over the r / l_P nodes on the line of sight."""
    n_nodes = r / l_P
    return node_load(GM) / n_nodes


def lag_field(GM: float, r: float) -> float:
    """Weak, static limit of the field equation (27.3): D = G M / (r c^2)."""
    return GM / (r * c**2)


def coupling() -> tuple[float, float]:
    """(27.3) coupling 2 pi / (hbar c sigma_LB) and Einstein's 8 pi G / c^4."""
    from .constants import hbar, sigma_LB

    return 2 * math.pi / (hbar * c * sigma_LB), 8 * math.pi * G / c**4


def redshift_ccr(GM: float, r_low: float, r_high: float) -> float:
    """Fractional frequency shift between two clocks from (27.7), D from (27.9)."""
    d_lo = lag_field(GM, r_low)
    diff = GM / c**2 * (r_high - r_low) / (r_low * r_high)  # D_low - D_high without cancellation
    return diff / (1 - d_lo)


def redshift_gr(GM: float, r_low: float, r_high: float) -> float:
    """Schwarzschild static clocks: nu_high/nu_low - 1 for light sent from the high clock down."""
    return math.expm1(0.5 * (math.log1p(-2 * GM / (r_high * c**2)) - math.log1p(-2 * GM / (r_low * c**2))))
