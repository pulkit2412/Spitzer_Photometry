# ==========================================================
# flux.py
# Flux conversion for Spitzer PBCD Images
# ==========================================================

import numpy as np


def pixel_scale_from_header(header):
    """
    Returns pixel scale in arcsec/pixel.
    """

    if "PXSCAL1" in header:
        return abs(float(header["PXSCAL1"]))

    if "CDELT1" in header:
        return abs(float(header["CDELT1"])) * 3600

    raise ValueError("Pixel scale not found in FITS header.")


def pixel_solid_angle(pixel_scale):
    """
    Returns pixel solid angle in steradians.
    """

    arcsec_to_rad = np.pi / (180.0 * 3600.0)

    theta = pixel_scale * arcsec_to_rad

    omega = theta ** 2

    return omega


def flux_per_pixel(pixel_value, pixel_scale):
    """
    Converts one pixel value from MJy/sr to Jy/pixel.
    """

    omega = pixel_solid_angle(pixel_scale)

    return pixel_value * 1e6 * omega


def integrated_flux(net_sum, pixel_scale):
    """
    Converts aperture sum (MJy/sr × pixels)
    into integrated flux (Jy).
    """

    omega = pixel_solid_angle(pixel_scale)

    flux = net_sum * 1e6 * omega

    return flux