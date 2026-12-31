# Machine Learning with Python (ML0101EN)

**Course link:** https://cognitiveclass.ai/courses/machine-learning-with-python


## Module 1: Supervised vs. Unsupervised Learning
- **Machine learning vs. statistical modeling:** Machine learning focuses on prediction from data. Statistical modeling focuses on explaining relationships under stated assumptions. They overlap.
- **Supervised learning:** Trains on labeled data. Classification predicts categories and regression predicts numbers.
- **Unsupervised learning:** Finds structure in unlabeled data, for example by clustering or dimensionality reduction.

## Module 2: Supervised Learning I
- **K-nearest neighbors:** Classifies a point by majority vote of its `k` closest neighbors. Scale the features first.
- **Decision trees:** Split data with a series of questions. They are easy to read and need little preparation, but overfit easily and can change a lot with small data changes.
- **Random forests:** Combine many trees built on random samples and features. They are usually more reliable than a single tree but harder to interpret.

## Module 3: Supervised Learning II
- **Regression:** Linear regression fits a straight-line relationship. Ridge and Lasso add penalties to limit large coefficients.
- **Model evaluation:** Use a train/test split or cross-validation.
- **Overfitting and underfitting:** Overfitting learns noise. Underfitting misses the pattern.
- **Metrics:**
  - Classification: accuracy, precision, recall, F1, confusion matrix
  - Regression: MAE, MSE, RMSE, R-squared

## Module 4: Unsupervised Learning
- **K-means:** Groups points around `k` centers. It is fast, but you must choose `k` and it works best on round clusters.
- **Hierarchical clustering:** Builds a tree of clusters (dendrogram). No need to choose `k` in advance, but it is slow on large data.
- **Agglomerative and divisive:** Agglomerative merges clusters bottom-up. Divisive splits them top-down.
- **Linkage (distance between clusters):** Single uses the closest pair, complete the farthest pair and average the mean distance.
- **Density-based (DBSCAN):** Finds dense regions of any shape and marks outliers as noise.

## Module 5: Dimensionality Reduction and Collaborative Filtering
- **Feature selection:** Keeps the most useful original features.
- **Feature extraction:** Creates new, fewer features, for example with PCA.
- **Collaborative filtering:** Recommends items using the ratings of similar users or items.
- **Challenges:** Sparse data, new users or items (cold start) and scaling.


