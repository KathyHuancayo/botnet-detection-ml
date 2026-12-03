# Botnet detection with machine learning

This is the code from my Systems Engineering thesis at Universidad de Lima (2020).
My advisor and I also published the work as a paper in the journal Sensors.

I wanted to see how well supervised models can detect botnet traffic and tell
different botnet families apart, using only flow-level features from the network
(ports, protocol, flow duration, packet counts and sizes, bytes per second, etc.).

I tested five classifiers with scikit-learn:

- Decision Tree
- Random Forest
- Gaussian Naive Bayes
- Support Vector Machine
- K-Nearest Neighbors

First I trained each model with default settings. Then I tuned them with
Grid Search, and the results got better. The folders with "GS" in the name
have those tuned versions.

## Datasets

I used two public datasets:

- ISOT botnet dataset
- CSE-CIC-IDS2018 (I call it CIC-AWS-2018 in the folder names)

The datasets are not in this repo because they are too big. The scripts read
the CSV files from a local path on my old laptop, so you need to change that
path before running them.

## Folders

The folder names are in Spanish, sorry about that.

| Folder | What's inside |
|---|---|
| `Modelo inicial ISOT` | First version of the five models on ISOT |
| `Dataset ISOT - Clase Mayoritaria Inicial` | Models trained on the majority class split of ISOT |
| `Dataset ISOT - Clase Mayoritaria con modelos GS` | Same split, with Grid Search |
| `Dataset ISOT - Clase Minoritaria Inicial` | Models trained on the minority class split of ISOT |
| `Dataset ISOT - Clase Minoritaria con modelos GS` | Same split, with Grid Search |
| `Modelo Decision Tree-ISOT` | ISOT models with Grid Search |
| `Modelo original CIC-AWS-2018` | First version of the models on CSE-CIC-IDS2018 |
| `Modelo Inicial CIC con filtrado por TCP` | Same dataset, keeping only TCP traffic |
| `Modelo Decision Tree - Dataset CIC-AWS-2018` | CSE-CIC-IDS2018 models with Grid Search |

## Tools

Python, pandas, NumPy, scikit-learn, matplotlib and seaborn.
I wrote the scripts in Spyder.

## Paper

Huancayo Ramos, K. S., Sotelo Monge, M. A., & Maestre Vidal, J. (2020).
Benchmark-Based Reference Model for Evaluating Botnet Detection Tools Driven
by Traffic-Flow Analytics. Sensors, 20(16), 4501.
https://doi.org/10.3390/s20164501

Thesis advisor: Marco Antonio Sotelo Monge.
