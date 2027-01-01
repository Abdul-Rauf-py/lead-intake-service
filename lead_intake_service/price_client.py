import csv
import requests

BASE_URL = "http://127.0.0.1:8000"
houses = [{"size_sqft" : 1500 , "bedrooms" : 4 , "age_years" : 20} , {"size_sqft" : 1400 , "bedrooms" : 4 , "age_years" : 2} , {"size_sqft" : 1700 , "bedrooms" : 5 , "age_years" : 10}]

def get_price(house):
    try:
        response = requests.post(f"{BASE_URL}/predict" , json = house , timeout = 10)
        status_code = response.status_code
        if status_code == 200:
            return response.json()["predicted_price"]
        else:
            print(f"Error {status_code} occurred.")
            return None
    except requests.exceptions.RequestException:
        print("API isn't reachable")
        return None

if __name__ == "__main__":
    result = []
    for i in houses:
        price = get_price(i)
        if price is not None:
            i["predicted_price"] = price
            result.append(i)
    if result:
        fieldnames = result[0].keys()
        with open ("predictions.csv" , "w" , newline = "") as file:
            writer = csv.DictWriter(file , fieldnames = fieldnames)
            writer.writeheader()
            writer.writerows(result)

