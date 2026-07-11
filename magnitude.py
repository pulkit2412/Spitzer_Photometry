# ==========================================================
# magnitude.py
# Vega Magnitude Calculation for Spitzer IRAC
# ==========================================================

import numpy as np


# Vega zero-point fluxes (Jy)

ZERO_POINTS = {

    "IRAC1": 280.9,

    "IRAC2": 179.7,

    "IRAC3": 115.0,

    "IRAC4": 64.13

}


def calculate_magnitude(flux_jy, band):

    if flux_jy <= 0:
        return None

    if band not in ZERO_POINTS:
        raise ValueError(f"Unknown band : {band}")

    F0 = ZERO_POINTS[band]

    magnitude = -2.5 * np.log10(flux_jy / F0)

    return magnitude