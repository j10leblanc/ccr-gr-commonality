import math

c = 299_792_458.0
hbar = 1.054_571_817e-34
G = 6.674_30e-11
l_P = math.sqrt(hbar * G / c**3)
sigma_LB = 1.0 / (4 * l_P**2)          # (9.4): one forced unit per area 4 l_P^2
GM_earth = 3.986_004_418e14            # m^3 s^-2 (IERS)
R_earth = 6.371_0e6                    # mean radius, m
GM_sun = 1.327_124_400_18e20           # nominal solar mass parameter
M_sun = GM_sun / G
T_sun = GM_sun / c**3                  # s
DAY = 86_400.0
YEAR = 365.25 * DAY
