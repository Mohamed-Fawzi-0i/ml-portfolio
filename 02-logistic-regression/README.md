# Who survived the Titanic, with logistic regression

**Question:** from ticket class, sex, age and fare, did this passenger survive?

## The data

**Titanic** on Kaggle: [kaggle.com/competitions/titanic](https://www.kaggle.com/competitions/titanic)
891 passengers, with real missing values: `Age` is missing for 177 and `Cabin` for 687.
No licence is stated on the competition page; the passenger records themselves are public history.

## Files

```
logistic_regression.ipynb   the whole project
README.md                   this file
data/titanic.csv            the data the notebook reads
figures/                    the two figures
```

## How to run it

`df = pd.read_csv("data/titanic.csv")`, then `Run all` (in Colab, upload the CSV into a `data` folder next to the notebook).

## Results

| | Value |
|---|---|
| Accuracy | 0.804 |
| Precision | 0.793 |
| Recall | 0.667 |

## What to take away

1. **Sex is the strongest signal:** the `Sex_male` multiplier is 0.077, so at equal class, age and fare a man's odds of surviving are about a thirteenth of a woman's.
2. **Class comes second:** each step down in ticket class multiplies the odds of survival by about 0.34.
3. **Accuracy alone misleads:** 62% of these passengers died, so a model that always answers "died" already scores 0.62. That is why precision and recall are in the table.
4. **Recall of 0.667 means a third of the real survivors are missed**, which is the number that matters if the decision is about saving people.

## The code

Every step is a few plain lines of pandas and scikit-learn: read the CSV, clean it, two plots, one train/test split, one `LogisticRegression`, the three scores printed with `round()`, and the confusion matrix drawn by `ConfusionMatrixDisplay`.

## What comes next

A decision tree, where the rules are readable instead of coefficients.
