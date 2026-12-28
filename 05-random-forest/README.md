# A random forest for wine quality

**Question:** from 11 chemical measurements, is this red wine good (score 6 or more) or not?

## The data

**Wine Quality (red)** on Kaggle: [kaggle.com/datasets/uciml/red-wine-quality-cortez-et-al-2009](https://www.kaggle.com/datasets/uciml/red-wine-quality-cortez-et-al-2009)
1599 wines, 11 measurements. Licence: **CC BY 4.0**.

## Files

```
random_forest.ipynb     the whole project
README.md               this file
data/wine-quality.csv   the data
figures/                the two figures
```

## How to run it

`df = pd.read_csv("data/wine-quality.csv")`, then `Run all` (in Colab, upload the CSV into a `data` folder next to the notebook).

## Results

| | Train | Test |
|---|---|---|
| One tree | 1.000 | 0.753 |
| **300 trees** | 1.000 | **0.809** |

Accuracy 0.809, precision 0.831, recall 0.807 on the test set.

## What to take away

1. **The difference between tree and forest shows on the test column only** (0.81 against 0.75), which is what averaging 300 trees does to their individual mistakes.
2. **1.00 on train is not an achievement**, it is a warning: the tree can memorise the rows.
3. **`alcohol` and `sulphates` carry most of the signal** (0.18 and 0.14), which matches what a winemaker would say.
4. **Importance is a ranking, not a cause:** it says what the model used, not what makes wine good.

## The code

Every step is a few plain lines of pandas and scikit-learn: read the CSV, turn the score into good/not good, one bar chart, one train/test split, one tree, one `RandomForestClassifier` with 300 trees, the scores printed with `round()`.

## What comes next

The other half of the series, where there is no answer column at all.
