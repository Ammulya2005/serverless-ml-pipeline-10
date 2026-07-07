from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
import pandas as pd
import joblib
import os

# Load the Iris dataset
iris = load_iris()

# Convert to DataFrame
df = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

# Add target column
df["target"] = iris.target

# Save dataset
dataset_path = os.path.join(os.path.dirname(__file__), "dataset.csv")
df.to_csv(dataset_path, index=False)

# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(iris.data, iris.target)

# Save trained model
model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
joblib.dump(model, model_path)

print("Model trained successfully.")
print(f"Dataset saved to: {dataset_path}")
print(f"Model saved to: {model_path}")