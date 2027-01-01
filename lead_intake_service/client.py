import requests

BASE_URL = "http://127.0.0.1:8000"
def get_user_summary(user_id):
    try:
        response = requests.get(f"{BASE_URL}/users/{user_id}/todos" , timeout = 10)
        status_code = response.status_code
        if status_code == 200:
            return response.json()
        else:
            print(f"Error {status_code} occurred.")
            return None
    except requests.exceptions.RequestException:
        print("API isn't reachable.")
        return None

if __name__ == "__main__":
    for i in [1 , 9 , 999]:
        result = get_user_summary(i)
        if result is not None:
            print(f"User {i}: {result['completed']} completed , {result['pending']} pending")

