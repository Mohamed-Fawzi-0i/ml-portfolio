# Sorting tumours by their cells with an SVM

**Question:** from 30 measurements taken off a cell sample, is this tumour malignant or benign?

## The data

**Breast Cancer Wisconsin (Diagnostic)** on Kaggle: [kaggle.com/datasets/uciml/breast-cancer-wisconsin-data](https://www.kaggle.com/datasets/uciml/breast-cancer-wisconsin-data)
569 samples, 30 numeric columns (radius, texture, perimeter, area, smoothness, concavity...), each one given as a mean, a standard error and a worst value. Licence: CC BY 4.0 (the file is the UCI original).

## Files

```
svc.ipynb                the whole project
README.md                this file
data/breast-cancer.csv   the data
figures/                 the two figures
```

## How to run it

`df = pd.read_csv("data/breast-cancer.csv")`, then `Run all` (in Colab, upload the CSV into a `data` folder next to the notebook).

## Results

| | Accuracy |
|---|---|
| Without scaling | 0.904 |
| **With StandardScaler** | **0.974** |

On the test set: benign precision 0.960 and recall 1.000, malignant precision 1.000 and recall 0.929.

## What to take away

1. **Scaling is not a detail:** the same model on the same data moves from 0.90 to 0.97 once the columns share one scale, because `area` and `perimeter` run into the thousands while `smoothness` sits near 0.1, and the SVM measures distances.
2. **Linear regression never needs this**, because each column gets its own coefficient and that coefficient absorbs the column's scale.
3. **0.97 on 114 test samples** means one sample either way moves the score by 0.009, so precision and recall per class are read next to it.
4. **The gap is real but modest**, because every column here is a positive measurement of the same kind. On data with mixed units the same step moves the score much further, and saying so is more convincing than overselling it.

## The code

Every step is a few plain lines of pandas and scikit-learn: read the CSV, one scatter plot, one train/test split, one `StandardScaler`, two `SVC` fits (without and with scaling), one `classification_report`, and one bar chart of the two accuracies.

## What comes next

A decision tree, where the rules are readable instead of coefficients.
