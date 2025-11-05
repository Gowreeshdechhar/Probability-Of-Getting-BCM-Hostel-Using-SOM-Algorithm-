import joblib
from sklearn.linear_model import LogisticRegression
import numpy as np

# Create dummy dataset (just for testing)
# 6 input features (like gender, department, year, etc.)
X = np.random.rand(100, 6)
y = np.random.randint(0, 2, 100)  # 0 or 1 for hostel eligibility

# Train a simple logistic regression model
model = LogisticRegression()
model.fit(X, y)

# Save the trained model
joblib.dump(model, "model.pkl")

print("✅ Dummy model.pkl created successfully!")
