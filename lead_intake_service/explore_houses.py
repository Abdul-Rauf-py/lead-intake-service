import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import joblib

file_name = "houses.csv"
model = None   # stays None if the file is missing

try:
    houses = pd.read_csv(file_name)
except FileNotFoundError:
    print("File not found.")
    houses = None

if houses is not None:
    X = houses[["size_sqft", "bedrooms", "age_years"]]   # features
    y = houses["price"]                                  # label
    model = LinearRegression()
    model.fit(X, y)                                      # train


def predict_price(size, bedrooms, age):
    if model is None:
        return None
    house = pd.DataFrame([[size, bedrooms, age]], columns=X.columns)
    return model.predict(house)[0]


if __name__ == "__main__" and houses is not None:
    # Test a second model on houses it has not seen
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
    test_model = LinearRegression()
    test_model.fit(X_train, y_train)
    error = mean_absolute_error(y_test, test_model.predict(X_test))

    print(f"Average test error: {error:.0f}")
    print(f"Predicted price: {predict_price(1400, 3, 10):.0f}")

    joblib.dump(model , "house_model.joblib")
    print("The model was saved.")