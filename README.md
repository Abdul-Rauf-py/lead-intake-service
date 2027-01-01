# Lead Intake Service

A beginner Python and n8n automation project. A form collects a lead, a Python API checks it, and n8n saves it and sends a notification for good leads. The same API also predicts house prices and summarises todo tasks.

## How the automation works

1. Someone fills in the n8n form.
2. n8n sends the details to the `/leads` API route.
3. The API checks the name, email and phone number.
4. Valid leads are saved to `clean_leads` and announced on Discord.
5. Invalid leads are saved to `rejected_leads` with the reasons.

## Features

- **Lead automation:** form, validation, sorting, storage and Discord notification.
- **Lead cleaning:** cleans a CSV file of leads and separates valid from rejected ones.
- **Price prediction:** a linear regression model using size, bedrooms and age.
- **Todo summary:** completed and pending counts from a public practice API.
- **Client scripts:** call the API and save predicted prices to CSV.

## Technologies

Python, FastAPI, Uvicorn, Pydantic, Requests, pandas, scikit-learn, joblib, n8n, Docker, Discord webhooks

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
| `n8n/` | The n8n workflow and its setup guide |
| `leads.csv`, `houses.csv` | Sample data |

## Run the Python API

Run these from the project folder:

```
pip install -r requirements.txt
python explore_houses.py
python -m uvicorn api:app --reload
```

Then open http://127.0.0.1:8000/docs to try it.

Other scripts: `python leads.py` cleans the sample leads. With the server running, use a second terminal for `python client.py` and `python price_client.py`.

## n8n automation

See the [n8n setup guide](n8n/README.md) to set up and use the workflow.

## API routes

| Method | Route | What it does |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/users/{user_id}/todos` | Completed and pending counts |
| POST | `/predict` | Predicted house price |
| POST | `/leads` | Whether a lead is valid, and why not |

## Limitations

- It runs on one computer. Docker, n8n and the API must all be running.
- The price model learned from only 12 sample houses, so its prices are for practice.
- Duplicate leads are checked in the CSV cleaner, not in the live form.
- The todo route returns 404 both for unknown users and when the external API cannot be reached.

## What I learned

- GET and POST requests, status codes, timeouts and error handling
- Keeping secrets out of code
- Training, testing and saving a model
- Building an API and connecting it to an n8n workflow
- Reading, cleaning and writing CSV files
