# Naive Bayes Classification (simple example)

from sklearn.naive_bayes import GaussianNB

# Training data (features: [height, weight])
X = [[180, 80], [170, 70], [160, 60], [165, 65], [155, 55]]
# Labels: 0 = Male, 1 = Female
y = [0, 0, 1, 1, 1]

# Create model
model = GaussianNB()

# Train model
model.fit(X, y)

# Predict new sample
prediction = model.predict([[172, 68]])
print("Predicted class:", "Female" if prediction[0] == 1 else "Male")
