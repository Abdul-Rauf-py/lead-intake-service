import pandas as pd
import joblib

file_name = "house_model.joblib"

def load_model(file_name):
    try:
        return joblib.load(file_name)
    except FileNotFoundError:
        print("The file was not found.")
        return None

def predict_price(model , size , bedrooms , age):
    houses = pd.DataFrame([[size , bedrooms , age]] , columns = ["size_sqft" , "bedrooms" , "age_years"])
    return model.predict(houses)[0]

if __name__ == "__main__":
    model = load_model(file_name)

    if model is not None:
        print(predict_price(model , 1400 , 3 , 10))
    else:
        print("No file found.")