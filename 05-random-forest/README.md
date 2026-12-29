# A random forest on diabetes

**Question:** from eight measurements, does this patient have diabetes?

## The data

**Pima Indians Diabetes** on Kaggle: [kaggle.com/datasets/uciml/pima-indians-diabetes-database](https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database)
768 patients, 8 numeric columns (glucose, blood pressure, skin thickness, insulin, BMI, age...), 268 of them with diabetes. Licence: as listed on the Kaggle page.

## Files

```
random_forest.ipynb   the whole project
README.md             this file
data/diabetes.csv     the data
figures/              the two figures
```

## How to run it

`df = pd.read_csv("data/diabetes.csv")`, then `Run all` (in Colab, upload the CSV into a `data` folder next to the notebook).

## Results

| | Train | Test |
|---|---|---|
| One tree | 1.000 | 0.682 |
| **300 trees** | 1.000 | **0.734** |

Accuracy 0.734, precision 0.644, recall 0.537 on the test set.

## What to take away

1. **The difference between tree and forest shows on the test column only** (0.73 against 0.68), which is what averaging 300 trees does to their individual mistakes.
2. **1.00 on train is not an achievement**, it is a warning: the tree can memorise the rows.
3. **Five columns use 0 where nothing was measured** (Insulin 374 times, SkinThickness 227, BloodPressure 35, BMI 11, Glucose 5). A glucose of 0 is not a reading, so those zeros go to NaN first and then become the median of their column, which means the median comes from real readings only, not from the zeros.
4. **`Glucose` and `BMI` carry most of the signal** (0.27 and 0.16), which is what a doctor would expect.
5. **Importance is a ranking, not a cause:** it says what the model used, not what causes diabetes.

## The code

Every step is a few plain lines of pandas and scikit-learn: read the CSV, replace the zeros with the median of their column, one bar chart, one train/test split, one tree, one `RandomForestClassifier` with 300 trees, the scores printed with `round()`.

## What comes next

The other half of the series, where there is no answer column at all.
