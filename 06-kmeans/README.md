# Finding penguin groups with k-means

**Question:** with no species column, do the measurements alone fall into natural groups?

## The data

**Palmer Penguins** on Kaggle: [kaggle.com/datasets/parulpandey/palmer-archipelago-antarctica-penguin-data](https://www.kaggle.com/datasets/parulpandey/palmer-archipelago-antarctica-penguin-data)
344 penguins, 342 after cleaning, four measurements. Licence: **CC0**.

## Files

```
kmeans.ipynb         the whole project
README.md            this file
data/penguins.csv    the data
figures/             the three figures
```

## How to run it

`df = pd.read_csv("data/penguins.csv")`, then `Run all` (in Colab, upload the CSV into a `data` folder next to the notebook).

## Results

| k | Silhouette |
|---|---|
| 2 | 0.532 |
| **3** | **0.447** |

Cluster sizes at k=3: 87, 123 and 132 penguins.

## What to take away

1. **There is no answer column, so there is no accuracy.** The score that fits clustering is silhouette: how tight each group is and how far it sits from the next one.
2. **Two groups are real, one is a merge.** Nobody told the algorithm about species: Gentoo comes out alone (123 of 123), Adelie almost alone (127 of 132), and Chinstrap is absorbed into the Adelie group (63 of them next to 24 Adelie). The cross-tab is the proof.
3. **Silhouette prefers two groups (0.53) over three (0.45)** while the species say three. That disagreement is normal and worth reading, not a mistake to hide.
4. **Scaling matters here:** body mass is in the thousands and bill depth in millimetres, so without scaling mass would decide everything on its own.

## The code

Every step is a few plain lines of pandas and scikit-learn: read the CSV, keep the four measurements, one `StandardScaler`, two plain loops over k (one for inertia, one for silhouette), two line plots, one `KMeans` at k=3.

## What comes next

A method that is allowed to say "this point belongs to no group": DBSCAN.
