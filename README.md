# Sensor Data Visualization with Python

**Five experiments · Python & Spyder · Simulated CSV readings**

How can you tell whether a refrigerator is warming up or a probe is drifting? In the last experiment, both probes follow the same cooling cycles. Subtracting the reference reading reveals a growing difference that is harder to see in the raw curves.

![Cold storage readings and their difference](previews/05_cold_storage.png)

Each script reads a local CSV with NumPy, prints a short result and draws two Matplotlib plots. All data is synthetic. No hardware, API key or internet connection is needed once the packages are installed.

## Run your first experiment in Spyder

1. Download and extract the ZIP. Keep the Python files and the **data** folder together.
2. In Spyder, open [01_greenhouse.py](01_greenhouse.py) and press **F5** to run the full file.
3. Look in the **Plots** pane or a separate figure window and check the IPython console. The warmest reading is **29.7 °C at 13:30**, with **48.7% relative humidity**.
4. Open the matching [sample CSV](data/01_greenhouse.csv) to inspect the readings. Each run replaces only the matching chart in **previews**.

If a package is missing, run this command from the extracted directory in an Anaconda Prompt or terminal using the same Python environment as Spyder.

```bash
python -m pip install -r requirements.txt
```

You can also run any experiment from that directory with a command such as `python 03_motor_vibration.py`. The scripts locate their data relative to the Python file, so Spyder can use a different working directory.

## Explore the experiments

| Program | Sample data | What to look for |
| --- | --- | --- |
| [01 · Greenhouse](01_greenhouse.py) | [288 readings at five-minute intervals](data/01_greenhouse.csv) | Compare temperature and relative humidity over one day. |
| [02 · Indoor air](02_air_quality.py) | [240 one-minute readings](data/02_air_quality.csv) | A ten-minute trailing average smooths two particle spikes. The largest reading is 65.1 µg/m³ and the highest average is 53.8 µg/m³. |
| [03 · Motor vibration](03_motor_vibration.py) | [2,048 samples at 1,024 Hz](data/03_motor_vibration.csv) | A fast Fourier transform separates a 35 Hz component from a smaller 105 Hz component. |
| [04 · Water tank](04_water_tank.py) | [Three hours of level readings](data/04_water_tank.csv) | The pump starts at or below 30% and stops at or above 80%. Three runs total 64 minutes. |
| [05 · Cold storage](05_cold_storage.py) | [72 hourly pairs](data/05_cold_storage.csv) | The difference first exceeds ±1 °C at hour 40. Orange dots mark all 30 readings outside the band. |

### Chart gallery

| Greenhouse | Indoor air |
| --- | --- |
| ![Temperature and humidity](previews/01_greenhouse.png) | ![Raw and smoothed PM2.5](previews/02_air_quality.png) |
| **Motor vibration** | **Tank refill cycles** |
| ![Waveform and spectrum](previews/03_motor_vibration.png) | ![Level and pump state](previews/04_water_tank.png) |

## Try it yourself

- Change `window` from 10 to 30 in the air-quality script. How much does the highest average fall? Each average appears at the end of its window.
- Change `tolerance` to 0.5 in the cold-storage script. Compare the first crossing with the original result.
- Experiment with `low` and `high` in the tank script. These settings change the calculated pump command. The recorded level stays fixed, so this exercise cannot predict the new water level.

To use another sample file, preserve the CSV header, numeric units and time order. The vibration analysis assumes evenly spaced samples. The thresholds are examples for learning only. No program controls equipment.

## About me

I’m **Abhishek Singh**, an author and trainer with a B.Tech. in Instrumentation and Control Engineering from SRM Institute of Science and Technology, India, and an M.Eng. in Analytical Instruments, Measurement and Sensor Technology from Coburg University of Applied Sciences, Germany.

My Raspberry Pi projects have involved logging sensor readings and building Python interfaces to display them. I created these exercises so that students can explore the same questions with a CSV file and a few lines of analysis. My favourite place to start is with a single reading. Find it in the file, locate it on the graph and ask what the surrounding readings tell you.

[CareerTree](https://www.careertree.in/) · [Amazon author page](https://www.amazon.com/stores/Abhishek-Singh/author/B0GCSY7SC5)

### Related books

- [Data Analytics for Sensor Data](https://play.google.com/store/books/details?id=1PNIEgAAQBAJ)
- [Practical Industrial Sensors](https://play.google.com/store/books/details?id=jLNHEgAAQBAJ)
- [Matplotlib for Python Developers](https://play.google.com/store/books/details?id=KS9HEgAAQBAJ)

## Feedback and testimonials

If you tried an experiment, open a GitHub issue and share which chart helped you understand the readings or where the explanation could be clearer. Please indicate whether I may quote your feedback here and how you would like to be credited.

<!-- Add approved testimonials here with the contributor's preferred attribution. -->
