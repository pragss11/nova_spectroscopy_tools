import numpy as np
import os
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d
from matplotlib.colors import LinearSegmentedColormap, Normalize


# --- CONSTANTS ---
c =  299792.458 # Speed of light in km/s
lambda_0 = 6562.8  # H-alpha in Angstroms

# --- COMMON RADIAL VELOCITY GRID ---
rv_min = -2000
rv_max = 0
rv_step = 2
rv_grid = np.arange(rv_min, rv_max + rv_step, rv_step)
rv_common = np.arange(rv_min, rv_max + rv_step, rv_step)

# --- DATASET ---
folder_path = r"D:\V612_Sct\Dynamic_spectra\normalized_text"
day_suffixes = ["10_45", "10_87", "12_45", "12_93", "14_88","16_45","17_05","17_49","18_57","21_47","25_44","27_45","29_44","36_69","37_45","39_53","39_69","40_50","40_67","42_44","43_44","43_66","45_43","50_50","52_44","54_45","54_50","55_42","56_46","58_43","59_44","61_44","62_44","64_43","66_41","69_44","74_40","75_40","78_40","81_40","82_61","83_61","84_61","85_43","86_38","87_60","89_61","91_40","92_40","93_38","93_60","94_39","97_38","98_39","99_39","101_38","106_39","108_36","111_35","113_36","114_35","115_35","116_35","117_35","119_37","120_34","123_35","126_34","127_35","128_34","134_33","135_34","137_32","139_33","141_33","142_33","143_33","144_33","145_33","146_32","147_33","148_33","150_34","151_32","152_32","156_32","157_33","159_32","160_32"]

# --- STORAGE ---
flux_matrix = []


day_labels = []

# --- LOAD AND INTERPOLATE ---
for suffix in day_suffixes:
    file_path = os.path.join(folder_path, f"day_{suffix}_norm.txt")
    try:
        data = np.loadtxt(file_path)
        wavelength = data[:, 0]
        flux = data[:, 1]

        # RV conversion
        rv = ((wavelength - lambda_0) / lambda_0) * c
        mask = (rv >= rv_min) & (rv <= rv_max)
        rv_filtered = rv[mask]
        flux_filtered = flux[mask]

        # Interpolation
        interp_flux = interp1d(rv_filtered, flux_filtered, kind='linear',
                               bounds_error=False, fill_value=np.nan)
        flux_interp = interp_flux(rv_common)

        flux_matrix.append(flux_interp)
        day_labels.append(suffix)

    except Exception as e:
        print(f"Error in {suffix}: {e}")

# --- 2D ARRAY ---
flux_matrix = np.array(flux_matrix)

# --- FIX: FLOOR LOW FLUX VALUES TO INCREASE BRIGHTNESS ---
flux_matrix = np.nan_to_num(flux_matrix, nan=0.0)
flux_matrix[flux_matrix < 0.1] = 0.1  # Minimum color brightness

# --- EDGES FOR RECTANGLES ---
rv_edges = np.arange(rv_min - rv_step/2, rv_max + rv_step, rv_step)

y_edges = np.arange(len(day_labels) + 1)

# --- CUSTOM RED-YELLOW COLOR MAP ---
custom_colors = ["black", "#BD1200", "yellow"]
custom_cmap = LinearSegmentedColormap.from_list("custom_fire", custom_colors)

# --- PLOT ---
plt.figure(figsize=(10, 6))
# Optional: check the flux range to choose appropriate limits
print("Min flux (nonzero):", np.nanmin(flux_matrix[flux_matrix > 0]))
print("Max flux:", np.nanmax(flux_matrix))

from matplotlib.colors import LogNorm
norm = LogNorm(vmin=0.1, vmax=np.nanmax(flux_matrix))

mesh = plt.pcolormesh(rv_edges, y_edges, flux_matrix,
                      cmap=custom_cmap, norm=norm, shading='auto')

peak_suffix = "40_50"
peak_index = day_labels.index(peak_suffix)

relative_labels = [f"{i - peak_index}" for i in range(len(day_labels))]  # Day count from peak
spacing = 10  # label every 10 days



cbar = plt.colorbar(mesh)
cbar.set_label("Normalized Flux", fontsize=18)
print(f"Expected: {len(day_suffixes)} days")
print(f"Loaded:   {len(flux_matrix)} spectra")

major_ticks = np.arange(rv_min, rv_max + 1, 500)
plt.xticks(ticks=major_ticks, labels=[f"{tick}" for tick in major_ticks], fontsize=10)
minor_ticks = np.arange(rv_min, rv_max + 1, 250)
plt.gca().set_xticks(minor_ticks, minor=True)
plt.tick_params(axis='x', which='minor', length=4, color='gray')  # subtle gray tick marks
plt.yticks(
    ticks=np.arange(len(day_labels)),
    labels=[
        rel_day if int(rel_day) % spacing == 0 else ""
        for rel_day in relative_labels
    ],
    fontsize=8
)
plt.xlabel("Radial Velocity (km/s)", fontsize=16)
plt.ylabel("Observation Day", fontsize=16)
plt.title("Dynamic Spectrum of V612 Sct", fontsize=18)
plt.savefig('Dynamic_plot_1.pdf')
plt.tight_layout()
plt.show()
