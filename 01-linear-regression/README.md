# Predicting fuel economy with linear regression

**Question:** how many miles per gallon does a car do, given its weight, engine size and model year?

## The data

**Auto-MPG** on Kaggle: [kaggle.com/datasets/uciml/autompg-dataset](https://www.kaggle.com/datasets/uciml/autompg-dataset)
398 cars sold in the USA between 1970 and 1982. Licence: **CC0 (public domain)**.
The original file is from the UCI Machine Learning Repository; `data/prepare.py` builds the CSV in `data/` from it.

## Files

```
linear_regression.ipynb   the whole project
README.md                 this file
data/auto-mpg.csv         the data the notebook reads
data/prepare.py           builds the CSV from the UCI file
figures/                  the two figures
```

## How to run it

The notebook reads the file directly: `df = pd.read_csv("data/auto-mpg.csv")`.
In Colab: download the data, create a folder named `data` next to the notebook, upload the CSV into it, then `Runtime` → `Run all`.

## Results

| | R² | MAE |
|---|---|---|
| Train (313 cars) | 0.829 | 2.54 mpg |
| **Test (79 cars)** | **0.792** | **2.46 mpg** |

The model explains 79% of the variation in fuel economy and is wrong by about 2.5 mpg on average.

## What to take away

1. **Weight is the main driver:** every 100 lb costs about 0.6 mpg.
2. **Model year matters:** each year newer is worth about +0.8 mpg.
3. **Origin, at equal weight and year:** US cars do about 2.9 mpg less than European ones, and Japanese cars are roughly level with European.
4. **The horsepower and displacement coefficients sit near zero** even though both matter in reality, because they repeat what weight already says. That is why a coefficient is never read on its own.

## The code

Every step is a few plain lines of pandas, seaborn and scikit-learn: read the CSV, clean it, two plots, one `sns.heatmap(df.corr(...))` for the correlation matrix, one train/test split, one `LinearRegression`, four score prints. No helper functions, no custom plotting code.

## What comes next

The same shape on a yes/no target, with logistic regression.
