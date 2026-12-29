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

Both models are tuned with 5-fold cross-validation on the training set, then refitted and scored on the test set once.

| | Train | Test | Mean CV |
|---|---|---|---|
| One tree (best depth 3) | 0.769 | 0.688 | 0.743 |
| **300 trees (best depth 4, leaf 3)** | 0.824 | **0.727** | **0.770** |

Accuracy 0.727, precision 0.658, recall 0.463 on the test set.

## What to take away

1. **The forest beats the tree on both counts** (0.727 against 0.688 on test, 0.770 against 0.743 on cross-validation), which is what averaging 300 trees does to their individual mistakes.
2. **Parameters were chosen on the training set only.** `GridSearchCV` with `cv=5` picked the depth and the leaf size, the models were refitted on the whole training set, and the test set was used once, at the end.
3. **Tuning did not flatter the model.** The untuned forest scored 0.734 on this one split and the tuned one 0.727, a difference of one patient in 154. That is inside the noise, and the cross-validation comparison is the more reliable of the two numbers.
4. **Recall is 0.463**, so at the default threshold the forest misses more than half of the patients who have diabetes. The fix is a lower threshold, not a different model.
5. **Five columns use 0 where nothing was measured** (Insulin 374 times, SkinThickness 227, BloodPressure 35, BMI 11, Glucose 5). Those zeros go to NaN and then to the median of their column, so the median comes from real readings only.
6. **`Glucose` (0.40) and `BMI` (0.17) carry most of the signal**, then `Age` (0.12) and `Insulin` (0.10). Importance is a ranking, not a cause.

## The code

Every step is a few plain lines of pandas and scikit-learn: read the CSV, replace the zeros with the median of their column, one bar chart, one train/test split, `GridSearchCV` over the candidate depths with `verbose=2` so every fit is printed, one tree, one `RandomForestClassifier` with 300 trees tuned the same way, the scores printed with `round()`.

## What comes next

The other half of the series, where there is no answer column at all.
