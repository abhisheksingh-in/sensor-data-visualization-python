"""Comparing a drifting probe with a reference. All readings are simulated for teaching."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
CSV = ROOT / "data" / "05_cold_storage.csv"
OUTPUT = ROOT / "previews" / "05_cold_storage.png"
TEAL, ORANGE, NAVY = "#007d77", "#cc501e", "#152e48"


def main():
    # Read the CSV relative to this script, even if Spyder starts elsewhere.
    data = np.genfromtxt(CSV, delimiter=",", names=True)
    fig, (top, bottom) = plt.subplots(2, 1, figsize=(10, 6))
    fig.subplots_adjust(left=.11, right=.96, top=.83, bottom=.11, hspace=.55)
    fig.suptitle("Comparing a drifting probe with a reference", x=.11, y=.97, ha="left",
                 fontsize=18, weight="bold", color=NAVY)
    fig.text(.11, .89, "SIMULATED DATA    /    SENSOR STUDIES    /    05",
             fontsize=9, color=TEAL, weight="bold")
    for ax in (top, bottom):
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_color("#adc0cc")
        ax.grid(axis="y", color="#dce6eb")
        ax.set_axisbelow(True)
        ax.tick_params(length=0, pad=6, colors=NAVY)

    hour = data["hour"]
    reference = data["reference_c"]
    probe = data["probe_c"]
    error = probe - reference
    tolerance = 1.0  # Illustrative comparison only
    outside = np.abs(error) > tolerance
    top.plot(hour, reference, color=TEAL, label="Reference")
    top.plot(hour, probe, color=ORANGE, label="Probe")
    top.set_ylabel("Temperature (°C)")
    top.legend(frameon=False, loc="upper left", ncol=2)
    bottom.axhspan(-tolerance, tolerance, color=TEAL, alpha=.1)
    bottom.plot(hour, error, color=NAVY)
    bottom.scatter(hour[outside], error[outside], color=ORANGE, s=16, zorder=3)
    bottom.set(xlabel="Elapsed time (h)", ylabel="Probe − ref. (°C)")
    print(f"Outside ±{tolerance:.1f} °C: {outside.sum()} of {len(hour)} readings")
    if outside.any():
        print(f"First crossing at hour {hour[outside][0]:.0f}")

    OUTPUT.parent.mkdir(exist_ok=True)
    fig.savefig(OUTPUT, dpi=140, facecolor="white")
    print(f"Saved {OUTPUT}")
    plt.show()


if __name__ == "__main__":
    main()
