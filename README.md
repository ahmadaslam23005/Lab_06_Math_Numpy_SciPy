# Lab 6 - Scientific Computing Toolkit Demonstration

Course: Artificial Intelligence (Undergraduate Level) | Topic: Scientific Computing with Math, NumPy and SciPy

## Objective

Apply `math`, NumPy, and SciPy to a real dataset and report verified scalar, array, linear-algebra, and statistical results.

## Context / Background

Engineering analysis depends on reliable numerical computation. The standard library's `math` module handles scalar functions, NumPy adds fast array operations and linear algebra, and SciPy adds higher-level scientific routines such as descriptive statistics and correlation tests. Using all three on the same dataset makes their roles and output types clear.

## Dataset or Input

The script downloads the UCI Iris dataset at runtime and caches it as `iris.data`:

> https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data

| Property | Value |
| --- | --- |
| Rows | 150 |
| Numeric features | sepal length, sepal width, petal length, petal width |
| Target label | species |
| Local cache | `iris.data` in this lab folder |

No manual data entry is needed. The download happens only when the cache file is absent.

## Detailed Methodology

1. Import `math`, `numpy`, `pandas`, and `scipy.stats`.
2. Call `load_iris()` to download the UCI file if needed and read it with named columns.
3. Convert the four numeric columns into a NumPy array and report its shape and column means.
4. Use `math.sqrt(16)` and `math.sin(math.pi / 2)` for scalar checks.
5. Build a 2x2 matrix and compute its determinant with `np.linalg.det()`.
6. Use `scipy.stats.describe()` on petal length for mean and variance.
7. Use `scipy.stats.pearsonr()` to measure the linear relationship between petal length and petal width.
8. Print each result with a label so it can be checked against the expected values.
9. Run the program with:

```bash
pip install numpy pandas scipy
py lab6_scientific.py
```

## Code Snapshot

```python
values = df[COLUMNS[:-1]].to_numpy()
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
```

## Expected Output

```text
Math sqrt(16): 4.0
Math sin(pi/2): 1.0
Array shape: (150, 4)
Column means: [5.84 3.05 3.76 1.2 ]
Matrix determinant: -2.0
Petal length mean: 3.76
Petal length variance: 3.11
Petal length-width correlation: 0.96
```

## Conclusion

The lab confirms that scalar maths, vectorised arrays, matrix operations, and scientific statistics can be combined in one short workflow. The Iris results also give a meaningful interpretation: petal length and petal width are strongly positively correlated, so the numerical output supports a real observation about the data rather than only a library demonstration.
