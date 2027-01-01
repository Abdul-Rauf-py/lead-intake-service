from fastapi import FastAPI , HTTPException
from api_practice import get_todos_for_user
from pydantic import BaseModel , Field
from predict import load_model , predict_price
from leads import validate_lead

app = FastAPI()
model = load_model("house_model.joblib")
@app.get("/")
def home():
    return {"message" : "how do you do?"}
@app.get("/users/{user_id}/todos")
def user_todos(user_id: int):
    result = get_todos_for_user(user_id)
    if result is None:
        raise HTTPException(status_code = 404 , detail = "Sorry, an error occurred.")
    completed , pending = result
    return {"user_id" : user_id , "completed" : completed , "pending" : pending}

class House(BaseModel):
    size_sqft: int = Field(gt=0)
    bedrooms: int = Field(gt=0)
    age_years: int = Field(ge=0)

class Lead(BaseModel):
    name : str
    email : str
    phone : str
    city : str
    message : str

@app.post("/predict")
def predict_house(house: House):
    if model is None:
        raise HTTPException(status_code = 503 , detail = "Model not available.")
    price = predict_price(model , house.size_sqft , house.bedrooms , house.age_years)
    return {"predicted_price" : round(price)}

@app.post("/leads")
def check_lead(lead: Lead):
    data = lead.model_dump()
    problems = validate_lead(data)
    return {"valid" : not problems , "problems" : problems}