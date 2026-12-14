!pip install pandas matplotlib scikit-learn


import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import silhouette_score

df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

numeric = df.select_dtypes(include="number").copy()
numeric = numeric.dropna(axis=1, how="all").fillna(numeric.median())

if numeric.shape[1] < 2:
    raise ValueError("Dataset needs at least two numeric columns.")

X = StandardScaler().fit_transform(numeric)

inertias = []
for k in range(1, 11):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(X)
    inertias.append(km.inertia_)

plt.plot(range(1, 11), inertias, marker="o")
plt.xlabel("Number of clusters (K)")
plt.ylabel("Inertia")
plt.title("Elbow Method")
plt.savefig("elbow_method.png")
plt.show()
plt.close()

k = int(input("Choose K from elbow plot (2 to 10): "))

if not 2 <= k <= min(10, len(X) - 1):
    raise ValueError("Invalid K for this dataset.")

km_labels = KMeans(
    n_clusters=k, random_state=42, n_init=10
).fit_predict(X)

hc_labels = AgglomerativeClustering(
    n_clusters=k, linkage="ward"
).fit_predict(X)

print("K-Means cluster counts:\n",
      pd.Series(km_labels).value_counts().sort_index())

print("Hierarchical cluster counts:\n",
      pd.Series(hc_labels).value_counts().sort_index())

print("K-Means silhouette:",
      round(silhouette_score(X, km_labels), 4))

print("Hierarchical silhouette:",
      round(silhouette_score(X, hc_labels), 4))

print("Elbow graph saved as elbow_method.png")
