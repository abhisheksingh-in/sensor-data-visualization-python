"""A day in the greenhouse. All readings are simulated for teaching."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
CSV = ROOT / "data" / "01_greenhouse.csv"
OUTPUT = ROOT / "previews" / "01_greenhouse.png"
TEAL, ORANGE, NAVY = "#007d77", "#cc501e", "#152e48"


def main():
    # Read the CSV relative to this script, even if Spyder starts elsewhere.
    data = np.genfromtxt(CSV, delimiter=",", names=True)
    fig, (top, bottom) = plt.subplots(2, 1, figsize=(10, 6))
    fig.subplots_adjust(left=.11, right=.96, top=.83, bottom=.11, hspace=.55)
    fig.suptitle("A day in the greenhouse", x=.11, y=.97, ha="left",
                 fontsize=18, weight="bold", color=NAVY)
    fig.text(.11, .89, "SIMULATED DATA    /    SENSOR STUDIES    /    01",
             fontsize=9, color=TEAL, weight="bold")
    for ax in (top, bottom):
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_color("#adc0cc")
        ax.grid(axis="y", color="#dce6eb")
        ax.set_axisbelow(True)
        ax.tick_params(length=0, pad=6, colors=NAVY)

    hour = data["hour"]
    temp = data["temp_c"]
    humidity = data["rh_pct"]
    top.plot(hour, temp, color=ORANGE)
    bottom.plot(hour, humidity, color=TEAL)
    top.set_ylabel("Temperature (°C)")
    bottom.set_ylabel("Humidity (% RH)")
    bottom.set_xlabel("Hour of day")
    for ax in (top, bottom):
        ax.set(xticks=np.arange(0, 25, 3), xlim=(0, 24))
    peak = temp.argmax()
    top.scatter(hour[peak], temp[peak], color=NAVY, zorder=3)
    print(f"Peak {temp[peak]:.1f} °C at hour {hour[peak]:.2f}")
    print(f"Humidity at peak temperature: {humidity[peak]:.1f}% RH")

    OUTPUT.parent.mkdir(exist_ok=True)
    fig.savefig(OUTPUT, dpi=140, facecolor="white")
    print(f"Saved {OUTPUT}")
    plt.show()


if __name__ == "__main__":
    main()
