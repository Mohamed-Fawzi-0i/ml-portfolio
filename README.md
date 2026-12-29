# Machine Learning projects

A series of small projects, each on real data, each in the same shape: cleaning, preprocessing, two figures, a model, evaluation, and an interpretation of the results.

Every project sits in its own folder with the full notebook, an English README, the dataset in `data/`, and the figures it produces.

| # | Project | Data | Headline result | Status |
|---|---------|------|-----------------|--------|
| 01 | [Linear Regression](01-linear-regression/) | Auto-MPG · 398 cars · CC0 | R² = 0.792 on test, mean error 2.46 mpg | done |
| 02 | [Logistic Regression](02-logistic-regression/) | Titanic · 891 passengers | accuracy 0.804 · recall 0.667 | done |
| 03 | [SVC / SVM](03-svc/) | Breast Cancer Wisconsin · 569 samples · CC BY 4.0 | accuracy 0.974 with scaling (0.904 without) | done |
| 04 | [Decision Tree](04-decision-tree/) | Heart Disease · 297 patients · public domain | accuracy 0.800 at depth 3 (0.700 unlimited) | done |
| 05 | [Random Forest](05-random-forest/) | Pima Diabetes · 768 patients | accuracy 0.734 (single tree 0.682) | done |
| 06 | [K-Means](06-kmeans/) | Penguins · 342 penguins · CC0 | silhouette 0.447 at k=3 | done |
| 07 | [DBSCAN](07-dbscan/) | Old Faithful · 272 eruptions · public domain | 2 clusters + 8 noise points · silhouette 0.771 | done |
| 08 | [XGBoost](08-xgboost/) | Telco Churn · 7032 customers · data © original authors | accuracy 0.797 · recall 0.521 (random forest 0.785) | done |

PCA is not in the series: none of these projects genuinely needed dimensionality reduction, so the slot stays open for a dataset with more columns than these.

## How to run any project

1. Open the notebook in its folder.
2. From GitHub: `Open in Colab`, or download it and upload it to [colab.research.google.com](https://colab.research.google.com).
3. `Runtime` → `Run all`. Nothing to install, and the data is in the project's `data` folder, so upload that folder next to the notebook in Colab.

## Licence

MIT — see [LICENSE](LICENSE).
