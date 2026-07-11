# ==========================================================
# load_fits.py
# Loads a FITS image and returns image + header
# ==========================================================

from astropy.io import fits


def load_fits(image_path):
    """
    Load a FITS image.

    Parameters
    ----------
    image_path : str
        Path to FITS file

    Returns
    -------
    image : numpy.ndarray
        FITS image data

    header : FITS Header
        FITS header
    """

    hdul = fits.open(image_path)

    image = hdul[0].data
    header = hdul[0].header

    hdul.close()

    return image, header