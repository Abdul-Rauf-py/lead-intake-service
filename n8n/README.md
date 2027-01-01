# n8n Lead Workflow

This workflow collects a lead through a form, checks it with the Python API, saves it and sends a Discord message for good leads.

## Flow

Form → HTTP Request (`/leads`) → IF valid
- **True:** save to `clean_leads`, then notify on Discord
- **False:** save to `rejected_leads` with the reasons

## Setup

1. Start the API from the main project folder:
   ```
   python -m uvicorn api:app --reload
   ```
2. Open Docker Desktop, then start n8n:
   ```
   docker volume create n8n_data
   docker run -it --rm --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n
   ```
3. Open http://localhost:5678 and create an account.
4. Create a new workflow and import `n8n_lead_workflow.json`.
5. Create two data tables with text columns `name`, `email`, `phone`, `city`, `message`:
   - `clean_leads`
   - `rejected_leads`, with an extra `problems` column
6. Select these tables again in the Data table nodes.
7. Add your own Discord webhook credential to the Discord node.
8. Publish the workflow.

The HTTP Request node uses `http://host.docker.internal:8000/leads`. If n8n cannot reach it, restart the API with `--host 0.0.0.0`, only on a network you trust.

## Use it

Open the form's Production URL, fill in the fields and submit. The form works only while Docker, n8n and the API are running on your computer.
