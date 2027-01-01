import requests
import os

def get_todo(todo_id):
    try:
        response = requests.get(f"https://jsonplaceholder.typicode.com/todos/{todo_id}", timeout=10)
        status = response.status_code
        if status == 200:
            return response.json() 
        else:
            print(f"An error occurred with error code:{status}")
            return None
    except requests.exceptions.RequestException:
        print("Could not reach the server.")
        return None

# print(get_todo(1))
# print(get_todo(99999))

def get_todos_for_user(user_id):
    try:
        response = requests.get(f"https://jsonplaceholder.typicode.com/todos?userId={user_id}", timeout = 10)
        status_code = response.status_code
        completed_count = 0
        pending_count = 0
        if status_code != 200:
            print(f"An error occurred with error code : {status_code}")
            return None
        todos = response.json()
        if not todos:
            print("No todos found for this user.")
            return None
        for todo in todos:
            if todo["completed"] == True:
                completed_count += 1
            else:
                pending_count += 1
        return completed_count , pending_count
    except requests.exceptions.RequestException:
        print("Could not reach the server.")
        return None

def create_todo(title , user_id):
    url = "https://jsonplaceholder.typicode.com/todos"
    new_todo = {"title" : title , "userId" : user_id , "completed" : False}
    try:
        response = requests.post(url , json = new_todo , timeout = 10)
        status_code = response.status_code
        if status_code == 201:
            return response.json()
        else:
            print(f"Error: {status_code} occurred.")
            return None
    except requests.exceptions.RequestException:
        print("Could not reach the server.")
        return None

def check_token(token):
    url = "https://httpbin.org/bearer"
    headers = {"Authorization" : f"Bearer {token}"}
    try:
        response = requests.get(url , headers = headers , timeout = 10)
        status_code = response.status_code
        if status_code == 200 :
            return response.json()
        else:
            print(f"Error: {status_code} occurred.")
            return None
    except requests.exceptions.RequestException:
        print("Could not reach the server.")
        return None

if __name__ == "__main__":

    result = get_todos_for_user(9)
    if result is not None:
        completed , pending = result
        print(f"{completed} completed , {pending} pending")

    # Day 1: GET requests, status codes, JSON

    print(create_todo("do work" , 1))

    # Day 2: POST requests, status codes

    token = os.getenv("API_TOKEN")
    if token is not None:
        print(check_token(token))
        print(check_token(""))
    else:
        print("Sorry no value of token has been set.")