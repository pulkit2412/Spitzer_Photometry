# ==========================================================
# photometry.py
# Aperture Photometry using photutils
# ==========================================================

import numpy as np

from photutils.aperture import CircularAperture
from photutils.aperture import CircularAnnulus
from photutils.aperture import aperture_photometry


def perform_photometry(image, x, y,
                       aperture_radius,
                       inner_radius,
                       outer_radius):

    position = (x, y)

    # --------------------------------------------------
    # Create Aperture
    # --------------------------------------------------

    aperture = CircularAperture(
        position,
        r=aperture_radius
    )

    phot_table = aperture_photometry(
        image,
        aperture
    )

    raw_counts = phot_table["aperture_sum"][0]

    # --------------------------------------------------
    # Create Background Annulus
    # --------------------------------------------------

    annulus = CircularAnnulus(
        position,
        r_in=inner_radius,
        r_out=outer_radius
    )

    annulus_mask = annulus.to_mask(method="center")

    annulus_data = annulus_mask.multiply(image)

    annulus_pixels = annulus_data[annulus_mask.data > 0]

    # --------------------------------------------------
    # Background Statistics
    # --------------------------------------------------

    background_median = np.median(annulus_pixels)

    background_std = np.std(annulus_pixels)

    # --------------------------------------------------
    # Areas
    # --------------------------------------------------

    aperture_area = aperture.area

    annulus_area = annulus.area

    background_pixels = len(annulus_pixels)

    # --------------------------------------------------
    # Background Counts
    # --------------------------------------------------

    background_counts = background_median * aperture_area

    # --------------------------------------------------
    # Net Counts
    # --------------------------------------------------

    net_counts = raw_counts - background_counts

    # --------------------------------------------------
    # Return Results
    # --------------------------------------------------

    return {

        "raw_counts": raw_counts,

        "background_median": background_median,

        "background_std": background_std,

        "background_counts": background_counts,

        "net_counts": net_counts,

        "aperture_area": aperture_area,

        "annulus_area": annulus_area,

        "background_pixels": background_pixels
    }