# Predicting customer churn with XGBoost

**Question:** which customers are about to leave, and does a boosted model beat a single tree and a random forest on the same data?

## The data

**Telco Customer Churn** on Kaggle: [kaggle.com/datasets/blastchar/telco-customer-churn](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)
7043 customers, 7032 after cleaning, 21 columns, most of them text.
Licence stated on the Kaggle page: **data files © original authors** (IBM sample data), with no open licence listed.

## Files

```
xgboost.ipynb            the whole project
README.md                this file
data/telco-churn.csv     the data
figures/                 the two figures
```

## How to run it

`df = pd.read_csv("data/telco-churn.csv")`, then `Run all` (in Colab, upload the CSV into a `data` folder next to the notebook).

## Results

| Model | Accuracy | Precision | Recall |
|---|---|---|---|
| Single tree | 0.724 | 0.481 | 0.500 |
| Random forest | 0.785 | 0.622 | 0.489 |
| **XGBoost** | **0.797** | **0.646** | **0.521** |

Early stopping halted after 73 of the 500 trees it was allowed.

## What to take away

1. **Boosting is not bagging:** the forest in project 05 grows 300 trees side by side on random samples and averages them, while XGBoost grows trees one after another, each trained on the mistakes of the ones before it.
2. **The table is the argument:** same data, same split, three ways of building trees, read across one row.
3. **Early stopping is the model choosing its own size:** it stopped at 73 trees because the validation score stopped improving.
4. **The contract columns dominate together** (0.18 and 0.15), just ahead of fibre-optic internet (0.22), which is the same story figure 1 tells by hand.
5. **Recall near 0.5 for all three is the honest result**, not a bug: churn is 27% of the data and the default 0.5 threshold was used. A retention team would lower the threshold and accept more false alarms.

## The code

Every step is a few plain lines of pandas and scikit-learn: read the CSV, clean it, two bar charts, one-hot encoding, one three-way split, one tree, one forest, one `XGBClassifier` with early stopping, and one loop printing the three scores.

## What comes next

Nothing in this series; the same seven steps work on any tabular problem.
