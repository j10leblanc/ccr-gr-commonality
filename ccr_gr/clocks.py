"""Clock comparisons. alpha is the measured fractional deviation from Delta U / c^2,
z = (1 + alpha) Delta U / c^2. Heights are above the ground clock."""
from .constants import R_earth

EXPERIMENTS = [
    dict(name="Pound-Snider 1965", where="Harvard tower", h_low=0.0, h_high=22.5,
         alpha=0.0, err=1.0e-2, ref="Pound & Snider 1965 (about 1%)"),
    dict(name="Tokyo Skytree 2020", where="optical lattice clocks", h_low=0.0, h_high=450.0,
         alpha=1.4e-5, err=9.1e-5, ref="Takamoto et al. 2020, Nat. Photon. 14, 411"),
    dict(name="Gravity Probe A 1976", where="maser on a rocket to 10,000 km", h_low=0.0, h_high=1.0e7,
         alpha=0.0, err=1.4e-4, ref="Vessot et al. 1980"),
    dict(name="Galileo 5 and 6 2018", where="eccentric orbits, 17,200-26,000 km radius",
         h_low=0.0, h_high=2.36e7 - R_earth, alpha=0.19e-5, err=2.48e-5,
         ref="Delva et al. 2018, PRL 121, 231101"),
]
GPS_RADIUS = 2.656_175e7  # m
