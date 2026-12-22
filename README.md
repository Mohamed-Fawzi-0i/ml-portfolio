# مشاريع Machine Learning الكلاسيكية

سلسلة مشاريع صغيرة، كل واحد على داتا حقيقية وبنفس الشكل: تنظيف، تجهيز، رسومات، موديل، تقييم، وتفسير النتايج.

كل مشروع في فولدر لوحده، وفيه الـ notebook كامل و`README.ar.md` بالشرح والنتايج.

| # | المشروع | الداتا | أهم نتيجة | الحالة |
|---|---------|-------|-----------|--------|
| 01 | [Linear Regression](01-linear-regression/) | Auto-MPG · ٣٩٨ عربية · CC0 | R² = 0.792 على الـ test، متوسط خطأ 2.46 mpg | جاهز |
| 02 | [Logistic Regression](02-logistic-regression/) | Titanic · ٨٩١ مسافر | accuracy 0.804 · recall 0.667 | جاهز |
| 03 | [SVC / SVM](03-svc/) | Wine · ١٧٨ عينة · ملك عام | accuracy 0.972 مع scaling (0.694 بدونه) | جاهز |
| 04 | [Decision Tree](04-decision-tree/) | Heart Disease · ٢٩٧ مريض · ملك عام | accuracy 0.800 بعمق ٣ (0.700 من غير حد) | جاهز |
| 05 | [Random Forest](05-random-forest/) | Wine Quality · ١٥٩٩ نبيتة · CC BY 4.0 | accuracy 0.809 (شجرة واحدة 0.753) | جاهز |
| 06 | [K-Means](06-kmeans/) | Penguins · ٣٤٢ بطريق · CC0 | silhouette 0.447 على ٣ مجموعات | جاهز |
| 07 | [DBSCAN](07-dbscan/) | Old Faithful · ٢٧٢ ثورة · ملك عام | مجموعتين + ٨ noise · silhouette 0.771 | جاهز |
| 08 | [XGBoost](08-xgboost/) | Telco Churn · ٧٠٣٢ عميل · حقوق أصحاب البيانات | accuracy 0.797 · recall 0.521 (RF 0.785) | جاهز |

PCA مش موجود في السلسلة: مفيش مشروع فيها كان محتاج تقليل أبعاد فعلاً، فالقالب موجود في أي وقت لو داتا أكبر احتاجته.

## إزاي تشغّل أي مشروع

1. افتح الـ notebook من الفولدر بتاعه.
2. من GitHub: `Open in Colab`، أو نزّله وارفعه على [colab.research.google.com](https://colab.research.google.com).
3. `Runtime` → `Run all`. مفيش أي تثبيت مطلوب، والداتا موجودة في فولدر `data` جوه كل مشروع، وارفع الفولدر مع الـ notebook في Colab.

## الترخيص

MIT — شوف [LICENSE](LICENSE).
