# ==========================================================
# error.py
# Magnitude Error Calculation
# ==========================================================

import numpy as np


def magnitude_error(
    net_counts,
    background_std,
    aperture_area,
    background_pixels
):
    """
    Computes the uncertainty in magnitude
    using aperture photometry error propagation.
    """

    if net_counts <= 0:
        return None

    # Flux uncertainty
    flux_error = np.sqrt(

        net_counts +

        aperture_area * (background_std ** 2) +

        ((aperture_area ** 2) / background_pixels)
        * (background_std ** 2)

    )

    # Magnitude uncertainty
    mag_error = 1.0857 * flux_error / net_counts

    return mag_error