# Lead Intake Service

A beginner Python project that brings three things together in one API: checking sales leads, predicting house prices and summarising todo tasks.

## Features

- **Lead cleaning:** tidies names, emails and phone numbers, and separates valid leads from rejected ones, with reasons.
- **Lead checking API:** checks a single lead and lists its problems.
- **Price prediction:** a linear regression model that estimates a price from size, bedrooms and age.
- **Todo summary:** counts a user's completed and pending tasks using a public practice API.
- **Client scripts:** call the API and save predicted prices to a CSV file.

## Technologies

Python, FastAPI, Uvicorn, Pydantic, Requests, pandas, scikit-learn, joblib

## Files

| File | Purpose |
|---|---|
| `api.py` | The API |
| `leads.py` | Lead cleaning and validation |
| `explore_houses.py` | Trains, tests and saves the price model |
| `predict.py` | Loads the saved model and predicts |
| `api_practice.py` | Requests to external APIs, including token practice |
| `client.py` | Gets todo summaries from the API |
| `price_client.py` | Gets price predictions and saves them to CSV |
| `leads.csv`, `houses.csv` | Sample data |

## Setup

```
pip install -r requirements.txt
```

Run all commands from the project folder.

## How to run

1. Train and save the model:
   ```
   python explore_houses.py
   ```
2. Start the server:
   ```
   python -m uvicorn api:app --reload
   ```
3. Open http://127.0.0.1:8000/docs to try the API.

To clean the sample leads:

```
python leads.py
```

With the server running, use a second terminal for the clients:

```
python client.py
python price_client.py
```

## API routes

| Method | Route | What it does |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/users/{user_id}/todos` | Completed and pending counts |
| POST | `/predict` | Predicted house price |
| POST | `/leads` | Whether a lead is valid, and why not |

## Limitations

- The model learned from only 12 sample houses, so its prices are practice, not real valuations.
- `/leads` does not check for duplicates or save leads.
- The todo route returns 404 both for unknown users and when the external API cannot be reached.
- It runs on your own computer only.

## What I learned

- Sending GET and POST requests and handling status codes, timeouts and errors
- Keeping secrets in environment variables
- Training, testing and saving a machine learning model
- Building an API and writing programs that call it
- Reading, cleaning and writing CSV files
