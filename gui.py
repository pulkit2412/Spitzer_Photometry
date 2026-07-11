# ==========================================================
# gui.py
# GUI for Spitzer Photometry
# ==========================================================

import tkinter as tk
from tkinter import filedialog
from tkinter import ttk

from load_fits import load_fits
from image_viewer import select_source
from photometry import perform_photometry
from flux import (
    pixel_scale_from_header,
    flux_per_pixel,
    integrated_flux
)
from magnitude import calculate_magnitude
from error import magnitude_error
from save_results import save_to_csv


# ---------------------------------------------------------
# Browse FITS file
# ---------------------------------------------------------

def browse_file():

    filename = filedialog.askopenfilename(
        title="Select FITS Image",
        filetypes=[
            ("FITS Files", "*.fits"),
            ("All Files", "*.*")
        ]
    )

    if filename:

        file_entry.delete(0, tk.END)
        file_entry.insert(0, filename)

        image, header = load_fits(filename)

        print("\nImage Loaded Successfully")
        print("Image Shape:", image.shape)

        print("\nHeader Information\n")

        keys = [
            "OBJECT",
            "TELESCOP",
            "INSTRUME",
            "BUNIT",
            "PXSCAL1",
            "PXSCAL2",
            "CDELT1",
            "CDELT2"
        ]

        for key in keys:
            if key in header:
                print(f"{key:10s} : {header[key]}")


# ---------------------------------------------------------
# Select source from image
# ---------------------------------------------------------

def show_image():

    filename = file_entry.get()

    if filename == "":
        return

    image, header = load_fits(filename)

    result = select_source(image)

    if result is None:
        return

    x, y = result

    x_entry.delete(0, tk.END)
    x_entry.insert(0, f"{x:.2f}")

    y_entry.delete(0, tk.END)
    y_entry.insert(0, f"{y:.2f}")


# ---------------------------------------------------------
# Calculate Photometry
# ---------------------------------------------------------

# ---------------------------------------------------------
# Calculate Photometry
# ---------------------------------------------------------

def calculate():

    filename = file_entry.get()

    if filename == "":
        return

    # ----------------------------------------
    # Load Image
    # ----------------------------------------

    image, header = load_fits(filename)

    # ----------------------------------------
    # Read User Inputs
    # ----------------------------------------

    x = float(x_entry.get())
    y = float(y_entry.get())

    aperture_radius = float(ap.get())
    inner_radius = float(ain.get())
    outer_radius = float(aout.get())

    # ----------------------------------------
    # Perform Photometry
    # ----------------------------------------

    results = perform_photometry(
        image,
        x,
        y,
        aperture_radius,
        inner_radius,
        outer_radius
    )

    # ----------------------------------------
    # Flux Calculation
    # ----------------------------------------

    pixel_scale = pixel_scale_from_header(header)

    flux_pixel = flux_per_pixel(
        results["background_median"],
        pixel_scale
    )

    flux_total = integrated_flux(
        results["net_counts"],
        pixel_scale
    )

    # ----------------------------------------
    # Band Selection
    # ----------------------------------------

    selected_band = band.get()

    if selected_band == "Auto Detect":

        channel = header.get("CHNLNUM")

        if channel == 1:
            selected_band = "IRAC1"

        elif channel == 2:
            selected_band = "IRAC2"

        elif channel == 3:
            selected_band = "IRAC3"

        elif channel == 4:
            selected_band = "IRAC4"

        else:
            selected_band = "IRAC1"

    # ----------------------------------------
    # Magnitude Calculation
    # ----------------------------------------

    magnitude = calculate_magnitude(
        flux_total,
        selected_band
    )

    # ----------------------------------------
    # Magnitude Error
    # ----------------------------------------

    mag_error = magnitude_error(
        results["net_counts"],
        results["background_std"],
        results["aperture_area"],
        results["background_pixels"]
    )

    # ----------------------------------------
    # Display Results
    # ----------------------------------------

    result_labels["Raw Counts"].config(
        text=f'{results["raw_counts"]:.3f}'
    )

    result_labels["Background Median"].config(
        text=f'{results["background_median"]:.6f}'
    )

    result_labels["Background Counts"].config(
        text=f'{results["background_counts"]:.3f}'
    )

    result_labels["Net Counts"].config(
        text=f'{results["net_counts"]:.3f}'
    )

    result_labels["Pixel Scale"].config(
        text=f"{pixel_scale:.4f} arcsec/pixel"
    )

    result_labels["Band"].config(
        text=selected_band
    )

    result_labels["Flux (Jy/pixel)"].config(
        text=f"{flux_pixel:.6e}"
    )

    result_labels["Integrated Flux (Jy)"].config(
        text=f"{flux_total:.6e}"
    )

    # ----------------------------------------
    # Display Magnitude
    # ----------------------------------------

    if magnitude is None:

        result_labels["Magnitude"].config(
            text="Invalid Flux"
        )

    else:

        result_labels["Magnitude"].config(
            text=f"{magnitude:.4f}"
        )

    # ----------------------------------------
    # Display Magnitude Error
    # ----------------------------------------

    if mag_error is None:

        result_labels["Magnitude Error"].config(
            text="---"
        )

    else:

        result_labels["Magnitude Error"].config(
            text=f"± {mag_error:.4f}"
        )

    # ----------------------------------------
    # Save Results to CSV
    # ----------------------------------------

    save_to_csv(

        image_name=filename,

        band=selected_band,

        x=x,

        y=y,

        aperture_radius=aperture_radius,

        inner_radius=inner_radius,

        outer_radius=outer_radius,

        raw_counts=results["raw_counts"],

        background_median=results["background_median"],

        background_counts=results["background_counts"],

        net_counts=results["net_counts"],

        pixel_scale=pixel_scale,

        flux_pixel=flux_pixel,

        integrated_flux=flux_total,

        magnitude=magnitude,

        magnitude_error=mag_error

    )

    print("\nPhotometry Completed Successfully")
# ==========================================================
# GUI
# ==========================================================

root = tk.Tk()

root.title("Spitzer Aperture Photometry")
root.geometry("800x800")
root.resizable(False, False)

# ---------------------------------------------------------

title = tk.Label(
    root,
    text="Spitzer Aperture Photometry",
    font=("Arial", 18, "bold")
)

title.pack(pady=15)

frame = tk.Frame(root)
frame.pack()

# ---------------------------------------------------------
# File Selection
# ---------------------------------------------------------

tk.Label(frame, text="Image File").grid(row=0, column=0, padx=10, pady=8)

file_entry = tk.Entry(frame, width=60)
file_entry.grid(row=0, column=1)

browse = tk.Button(
    frame,
    text="Browse",
    command=browse_file
)

browse.grid(row=0, column=2, padx=8)

# ---------------------------------------------------------
# Band Selection
# ---------------------------------------------------------

tk.Label(frame, text="Band").grid(row=1, column=0)

band = ttk.Combobox(
    frame,
    values=[
        "Auto Detect",
        "IRAC1",
        "IRAC2",
        "IRAC3",
        "IRAC4"
    ],
    state="readonly",
    width=20
)

band.current(0)
band.grid(row=1, column=1, sticky="w")

# ---------------------------------------------------------
# Coordinates
# ---------------------------------------------------------

tk.Label(frame, text="X Coordinate").grid(row=2, column=0, pady=5)

x_entry = tk.Entry(frame, width=15)
x_entry.grid(row=2, column=1, sticky="w")

tk.Label(frame, text="Y Coordinate").grid(row=3, column=0, pady=5)

y_entry = tk.Entry(frame, width=15)
y_entry.grid(row=3, column=1, sticky="w")

# ---------------------------------------------------------
# Aperture Settings
# ---------------------------------------------------------

tk.Label(frame, text="Aperture Radius").grid(row=4, column=0, pady=5)

ap = tk.Entry(frame, width=15)
ap.insert(0, "10")
ap.grid(row=4, column=1, sticky="w")

tk.Label(frame, text="Annulus Inner Radius").grid(row=5, column=0, pady=5)

ain = tk.Entry(frame, width=15)
ain.insert(0, "12")
ain.grid(row=5, column=1, sticky="w")

tk.Label(frame, text="Annulus Outer Radius").grid(row=6, column=0, pady=5)

aout = tk.Entry(frame, width=15)
aout.insert(0, "20")
aout.grid(row=6, column=1, sticky="w")

# ---------------------------------------------------------
# Buttons
# ---------------------------------------------------------

tk.Button(
    root,
    text="Show Image",
    width=20,
    command=show_image
).pack(pady=10)

tk.Button(
    root,
    text="Calculate",
    width=20,
    command=calculate
).pack()

# ---------------------------------------------------------
# Results
# ---------------------------------------------------------

results = tk.LabelFrame(root, text="Results")
results.pack(fill="both", expand=True, padx=20, pady=20)

labels = [
    "Raw Counts",
    "Background Median",
    "Background Counts",
    "Net Counts",
    "Pixel Scale",
    "Band",
    "Flux (Jy/pixel)",
    "Integrated Flux (Jy)",
    "Magnitude",
    "Magnitude Error"
]

result_labels = {}

for i, txt in enumerate(labels):

    tk.Label(
        results,
        text=txt,
        width=25,
        anchor="w"
    ).grid(row=i, column=0, pady=5)

    value = tk.Label(
        results,
        text="---",
        width=20,
        anchor="w"
    )

    value.grid(row=i, column=1)

    result_labels[txt] = value

# ---------------------------------------------------------

root.mainloop()