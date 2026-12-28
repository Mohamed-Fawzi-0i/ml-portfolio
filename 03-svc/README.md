# Sorting wines by grape variety with an SVM

**Question:** from 13 chemical measurements, which of three grape varieties is this wine?

## The data

**Wine** on Kaggle: [kaggle.com/datasets/uciml/wine](https://www.kaggle.com/datasets/uciml/wine)
178 samples from three Italian cultivars, 13 chemical columns. Licence: **public domain** (the original file is from UCI).

## Files

```
svc.ipynb      the whole project
README.md      this file
data/wine.csv  the data
figures/       the two figures
```

## How to run it

`df = pd.read_csv("data/wine.csv")`, then `Run all` (in Colab, upload the CSV into a `data` folder next to the notebook).

## Results

| | Accuracy |
|---|---|
| Without scaling | 0.694 |
| **With StandardScaler** | **0.972** |

## What to take away

1. **Scaling is not a detail:** the same model on the same data jumps from 0.69 to 0.97 once the columns share one scale, because `proline` runs into the thousands while `hue` sits near 1, and the SVM measures distances.
2. **Linear regression never needs this**, because each column gets its own coefficient and that coefficient absorbs the column's scale.
3. **0.97 on 36 test wines is a small-data result**: one wine either way moves it by 0.03, so precision and recall per class are read instead of a single number.
4. **The model confuses the two classes that overlap**, which is what the per-class table shows.

## The code

Every step is a few plain lines of pandas and scikit-learn: read the CSV, one scatter plot, one train/test split, one `StandardScaler`, two `SVC` fits (without and with scaling), one `classification_report`, and one bar chart of the two accuracies.

## What comes next

A decision tree, where the rules are readable instead of coefficients.
