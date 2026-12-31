"""Tank level and refill pump cycles. All readings are simulated for teaching."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
CSV = ROOT / "data" / "04_water_tank.csv"
OUTPUT = ROOT / "previews" / "04_water_tank.png"
TEAL, ORANGE, NAVY = "#007d77", "#cc501e", "#152e48"


def main():
    # Read the CSV relative to this script, even if Spyder starts elsewhere.
    data = np.genfromtxt(CSV, delimiter=",", names=True)
    fig, (top, bottom) = plt.subplots(2, 1, figsize=(10, 6))
    fig.subplots_adjust(left=.11, right=.96, top=.83, bottom=.11, hspace=.55)
    fig.suptitle("Tank level and refill pump cycles", x=.11, y=.97, ha="left",
                 fontsize=18, weight="bold", color=NAVY)
    fig.text(.11, .89, "SIMULATED DATA    /    SENSOR STUDIES    /    04",
             fontsize=9, color=TEAL, weight="bold")
    for ax in (top, bottom):
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_color("#adc0cc")
        ax.grid(axis="y", color="#dce6eb")
        ax.set_axisbelow(True)
        ax.tick_params(length=0, pad=6, colors=NAVY)

    minute = data["minute"]
    level = data["level_pct"]
    low, high = 30, 80
    # Between the two thresholds the pump keeps its previous state.
    running = False
    states = []
    for reading in level:
        if reading <= low:
            running = True
        elif reading >= high:
            running = False
        states.append(int(running))
    top.plot(minute, level, color=TEAL)
    for limit in (low, high):
        top.axhline(limit, color=ORANGE, linestyle="--", linewidth=1)
    top.set(ylabel="Tank level (%)", ylim=(15, 95))
    bottom.fill_between(minute, states, step="post", color=TEAL, alpha=.2)
    bottom.step(minute, states, where="post", color=TEAL)
    bottom.set(yticks=[0, 1], yticklabels=["Off", "On"], ylim=(-.1, 1.2),
               xlabel="Elapsed time (min)", ylabel="Pump command")
    for ax in (top, bottom):
        ax.set_xlim(minute[0], minute[-1])
    starts = np.count_nonzero(np.diff([0] + states) == 1)
    print(f"Pump starts: {starts}, runtime: {np.dot(np.diff(minute), states[:-1]):.0f} min")

    OUTPUT.parent.mkdir(exist_ok=True)
    fig.savefig(OUTPUT, dpi=140, facecolor="white")
    print(f"Saved {OUTPUT}")
    plt.show()


if __name__ == "__main__":
    main()
