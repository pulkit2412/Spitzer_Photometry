# ==========================================================
# image_viewer.py
# Display FITS image and let user click on a source
# ==========================================================

import matplotlib.pyplot as plt
import numpy as np

from astropy.visualization import PercentileInterval
from astropy.visualization import ImageNormalize


def select_source(image):

    interval = PercentileInterval(99.5)

    norm = ImageNormalize(
        image,
        interval=interval
    )

    fig, ax = plt.subplots(figsize=(8,8))

    ax.imshow(
        image,
        origin="lower",
        cmap="gray",
        norm=norm
    )

    ax.set_title("Click on the source")

    point = plt.ginput(1)

    plt.close()

    if len(point) == 0:
        return None

    x = point[0][0]
    y = point[0][1]

    return x, y