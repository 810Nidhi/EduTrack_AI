
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. Load the dataset
data = pd.read_csv("dataset/student-mat.csv", sep=";")

# 2. Select five input features
features = [
    "G1",
    "G2",
    "studytime",
    "failures",
    "absences"
]

X = data[features]
y = data["G3"]

# 3. Divide data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# 4. Create and train the model
model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

# 5. Make predictions
predictions = model.predict(X_test)

# 6. Check model performance
mae = mean_absolute_error(y_test, predictions)
rmse = mean_squared_error(y_test, predictions) ** 0.5
r2 = r2_score(y_test, predictions)

print("MODEL PERFORMANCE")
print("-----------------")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 3))

# 7. Save the trained model
joblib.dump(
    {
        "model": model,
        "features": features
    },
    "models/model_simple.pkl"
)

print("\nModel saved successfully!")
