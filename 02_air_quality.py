"""Indoor particles after two cooking events. All readings are simulated for teaching."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
CSV = ROOT / "data" / "02_air_quality.csv"
OUTPUT = ROOT / "previews" / "02_air_quality.png"
TEAL, ORANGE, NAVY = "#007d77", "#cc501e", "#152e48"


def main():
    # Read the CSV relative to this script, even if Spyder starts elsewhere.
    data = np.genfromtxt(CSV, delimiter=",", names=True)
    fig, (top, bottom) = plt.subplots(2, 1, figsize=(10, 6))
    fig.subplots_adjust(left=.11, right=.96, top=.83, bottom=.11, hspace=.55)
    fig.suptitle("Indoor particles after two cooking events", x=.11, y=.97, ha="left",
                 fontsize=18, weight="bold", color=NAVY)
    fig.text(.11, .89, "SIMULATED DATA    /    SENSOR STUDIES    /    02",
             fontsize=9, color=TEAL, weight="bold")
    for ax in (top, bottom):
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_color("#adc0cc")
        ax.grid(axis="y", color="#dce6eb")
        ax.set_axisbelow(True)
        ax.tick_params(length=0, pad=6, colors=NAVY)

    minute = data["minute"]
    pm = data["pm25_ug_m3"]
    # Align each trailing average with the last sample in its window.
    window = 10
    average = np.convolve(pm, np.ones(window) / window, mode="valid")
    top.plot(minute, pm, color=ORANGE, label="One-minute readings")
    bottom.plot(minute[window - 1:], average, color=TEAL,
                label=f"{window}-minute trailing mean")
    for ax in (top, bottom):
        ax.set(xlim=(0, 240), ylim=(0, pm.max() * 1.2), ylabel="PM2.5 (µg/m³)")
        ax.legend(frameon=False, loc="upper right")
    bottom.set_xlabel("Elapsed time (min)")
    print(f"Highest reading {pm.max():.1f}, highest mean {average.max():.1f} µg/m³")

    OUTPUT.parent.mkdir(exist_ok=True)
    fig.savefig(OUTPUT, dpi=140, facecolor="white")
    print(f"Saved {OUTPUT}")
    plt.show()


if __name__ == "__main__":
    main()
