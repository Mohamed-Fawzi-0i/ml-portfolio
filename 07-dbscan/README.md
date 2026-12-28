# DBSCAN on the Old Faithful geyser

**Question:** do the eruptions of Old Faithful fall into natural groups, and are there eruptions that fit neither?

## The data

**Old Faithful** on Kaggle: [kaggle.com/datasets/janithwanni/old-faithful](https://www.kaggle.com/datasets/janithwanni/old-faithful)
272 eruptions, two columns: how long the eruption lasted and how long the wait was until the next one. Licence: **public domain**.

## Files

```
dbscan.ipynb             the whole project
README.md                this file
data/old-faithful.csv    the data
figures/                 the two figures
```

## How to run it

`df = pd.read_csv("data/old-faithful.csv")`, then `Run all` (in Colab, upload the CSV into a `data` folder next to the notebook).

## Results

| eps | Clusters | Noise |
|---|---|---|
| 0.2 | 2 | 25 |
| **0.3** | **2** | **8** |
| 0.5 | 1 | 0 |

Silhouette on the clustered points: 0.771.

## What to take away

1. **Two real regimes:** short eruptions (about 2 minutes) are followed by a 54-minute wait on average, long eruptions (about 4.3 minutes) by an 80-minute wait.
2. **The noise is the lesson:** 8 eruptions sit in the empty space between the two regimes, and DBSCAN is the only model in this series allowed to say they belong to neither.
3. **`eps` is the whole model:** 0.2 turns 25 eruptions into noise and 0.5 merges everything into one cluster, so showing the three values is the honest way to report it.
4. **A silhouette of 0.77 is high because the two groups really are separated**, and it is computed without the noise points, which the algorithm never assigned.

## The code

Every step is a few plain lines of pandas and scikit-learn: read the CSV, one scatter plot, one `StandardScaler`, one loop over three `eps` values, one `DBSCAN` at eps=0.3.

## What comes next

The series is complete; any new model takes the same shape.
