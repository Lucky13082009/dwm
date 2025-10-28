# K-Means Clustering (easy version)

from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import numpy as np

# Sample data points
X = np.array([
    [1, 2],
    [1.5, 1.8],
    [5, 8],
    [8, 8],
    [1, 0.6],
    [9, 11]
])

# Apply K-Means (choose 2 clusters)
kmeans = KMeans(n_clusters=2)
kmeans.fit(X)

# Get cluster centers and labels
print("Centers:\n", kmeans.cluster_centers_)
print("Labels:", kmeans.labels_)

# Plot
plt.scatter(X[:,0], X[:,1], c=kmeans.labels_, cmap='rainbow')
plt.scatter(kmeans.cluster_centers_[:,0], kmeans.cluster_centers_[:,1], color='black', marker='X', s=200)
plt.title("K-Means Clustering Example")
plt.show()
