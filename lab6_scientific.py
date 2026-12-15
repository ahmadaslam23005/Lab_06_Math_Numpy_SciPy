"""Lab 6: math, NumPy, and SciPy on a downloaded UCI dataset."""

import math
from pathlib import Path
from urllib.request import urlretrieve

import numpy as np
import pandas as pd
from scipy import stats

DATA_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data"
HERE = Path(__file__).parent
LOCAL_FILE = HERE / "iris.data"
COLUMNS = ["sepal_length", "sepal_width", "petal_length", "petal_width", "species"]


def load_data():
    """Download the UCI Iris data and return a DataFrame."""
    if not LOCAL_FILE.exists():
        urlretrieve(DATA_URL, LOCAL_FILE)
    return pd.read_csv(LOCAL_FILE, header=None, names=COLUMNS)


if __name__ == "__main__":
    df = load_data()
    values = df[COLUMNS[:-1]].to_numpy()

    print("Math sqrt(16):", math.sqrt(16))
    print("Math sin(pi/2):", round(math.sin(math.pi / 2), 2))
    print("Array shape:", values.shape)
    print("Column means:", np.round(values.mean(axis=0), 2))

    matrix = np.array([[1, 2], [3, 4]])
    print("Matrix determinant:", round(np.linalg.det(matrix), 2))

    petal = df["petal_length"].to_numpy()
    description = stats.describe(petal)
    print("Petal length mean:", round(description.mean, 2))
    print("Petal length variance:", round(description.variance, 2))

    correlation, _ = stats.pearsonr(df["petal_length"], df["petal_width"])
    print("Petal length-width correlation:", round(correlation, 2))
