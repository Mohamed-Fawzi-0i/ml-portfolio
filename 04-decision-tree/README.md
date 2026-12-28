# Reading a decision tree on heart data

**Question:** from 13 clinical measurements, does this patient have heart disease?

## The data

**Heart Disease UCI (Cleveland)** on Kaggle: [kaggle.com/datasets/ronitf/heart-disease-uci](https://www.kaggle.com/datasets/ronitf/heart-disease-uci)
303 patients, 297 after cleaning. Licence: **public domain** (the original file is from UCI).

## Files

```
decision_tree.ipynb   the whole project
README.md             this file
data/heart.csv        the data
figures/              the two figures
```

## How to run it

`df = pd.read_csv("data/heart.csv")`, then `Run all` (in Colab, upload the CSV into a `data` folder next to the notebook).

## Results

| | Train | Test |
|---|---|---|
| Tree with no depth limit | 1.000 | 0.700 |
| **Tree at depth 3** | 0.844 | **0.800** |

Accuracy 0.800, precision 0.786, recall 0.786 on the test set.

## What to take away

1. **The unlimited tree memorises:** 1.00 on the rows it learned from and 0.70 on rows it has never seen. That gap is overfitting, and the depth curve is how you catch it.
2. **Depth 3 is the trade:** slightly worse on train, better and steadier on test, and short enough to explain to a doctor.
3. **The first question the tree asks is `thal`**, the thalassemia result, not age or cholesterol: the same handful of columns a cardiologist would reach for.
4. **No scaling anywhere:** a tree compares a column with itself, so units never matter, which is the difference from SVM and k-means.

## The code

Every step is a few plain lines of pandas and scikit-learn: read the CSV, drop the rows with holes, one loop over `max_depth`, one `plot_tree`, and the scores printed with `round()`.

## What comes next

One tree is noisy, so average three hundred of them.
