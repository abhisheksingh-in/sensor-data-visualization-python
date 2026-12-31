"""Motor vibration in time and frequency. All readings are simulated for teaching."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
CSV = ROOT / "data" / "03_motor_vibration.csv"
OUTPUT = ROOT / "previews" / "03_motor_vibration.png"
TEAL, ORANGE, NAVY = "#007d77", "#cc501e", "#152e48"


def main():
    # Read the CSV relative to this script, even if Spyder starts elsewhere.
    data = np.genfromtxt(CSV, delimiter=",", names=True)
    fig, (top, bottom) = plt.subplots(2, 1, figsize=(10, 6))
    fig.subplots_adjust(left=.11, right=.96, top=.83, bottom=.11, hspace=.55)
    fig.suptitle("Motor vibration in time and frequency", x=.11, y=.97, ha="left",
                 fontsize=18, weight="bold", color=NAVY)
    fig.text(.11, .89, "SIMULATED DATA    /    SENSOR STUDIES    /    03",
             fontsize=9, color=TEAL, weight="bold")
    for ax in (top, bottom):
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_color("#adc0cc")
        ax.grid(axis="y", color="#dce6eb")
        ax.set_axisbelow(True)
        ax.tick_params(length=0, pad=6, colors=NAVY)

    time = data["seconds"]
    accel = data["accel_m_s2"]
    # The record contains complete cycles at both simulated frequencies.
    dt = (time[-1] - time[0]) / (len(time) - 1)
    freq = np.fft.rfftfreq(len(time), dt)
    amplitude = np.abs(np.fft.rfft(accel - accel.mean())) / len(time)
    amplitude[1:(-1 if len(time) % 2 == 0 else None)] *= 2
    peak = amplitude.argmax()
    top.plot(time, accel, color=TEAL)
    top.set(xlim=(0, .2), xlabel="Time (s) • first 200 ms", ylabel="Accel. (m/s²)")
    bottom.plot(freq, amplitude, color=ORANGE)
    bottom.set(xlim=(0, 160), xlabel="Frequency (Hz)", ylabel="Amplitude (m/s²)")
    bottom.text(freq[peak] + 4, amplitude[peak] * .85, f"{freq[peak]:.1f} Hz")
    print(f"Dominant vibration frequency: {freq[peak]:.1f} Hz")

    OUTPUT.parent.mkdir(exist_ok=True)
    fig.savefig(OUTPUT, dpi=140, facecolor="white")
    print(f"Saved {OUTPUT}")
    plt.show()


if __name__ == "__main__":
    main()
