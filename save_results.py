# ==========================================================
# save_results.py
# Save Photometry Results to CSV
# ==========================================================

import csv
import os


def save_to_csv(
    image_name,
    band,
    x,
    y,
    aperture_radius,
    inner_radius,
    outer_radius,
    raw_counts,
    background_median,
    background_counts,
    net_counts,
    pixel_scale,
    flux_pixel,
    integrated_flux,
    magnitude,
    magnitude_error
):

    filename = "photometry_results.csv"

    file_exists = os.path.isfile(filename)

    with open(filename, "a", newline="") as csvfile:

        writer = csv.writer(csvfile)

        # Write header only once
        if not file_exists:

            writer.writerow([
                "Image",
                "Band",
                "X",
                "Y",
                "Aperture Radius",
                "Inner Radius",
                "Outer Radius",
                "Raw Counts",
                "Background Median",
                "Background Counts",
                "Net Counts",
                "Pixel Scale (arcsec/pixel)",
                "Flux (Jy/pixel)",
                "Integrated Flux (Jy)",
                "Magnitude",
                "Magnitude Error"
            ])

        writer.writerow([
            image_name,
            band,
            round(x, 3),
            round(y, 3),
            aperture_radius,
            inner_radius,
            outer_radius,
            raw_counts,
            background_median,
            background_counts,
            net_counts,
            pixel_scale,
            flux_pixel,
            integrated_flux,
            magnitude,
            magnitude_error
        ])