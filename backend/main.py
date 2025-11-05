from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib

# Initialize FastAPI app
app = FastAPI()

# Allow frontend (React) to connect to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://localhost:5173"] for more security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define input data structure expected from frontend
class HostelData(BaseModel):
    gender: int
    department: int
    year: int
    distance_from_college: float
    family_income: float
    previous_sem_marks: float

# Load your trained model (make sure model.pkl is in the same folder)
import os
model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
model = joblib.load(model_path)


@app.get("/")
def home():
    return {"message": "🏠 Hostel Prediction API is running successfully!"}

@app.post("/predict")
def predict(data: HostelData):
    try:
        # Convert data into list for prediction
        input_features = [[
            data.gender,
            data.department,
            data.year,
            data.distance_from_college,
            data.family_income,
            data.previous_sem_marks
        ]]
        
        # Make prediction
        prediction = model.predict(input_features)[0]

        # Return readable output
        result = "Eligible for Hostel" if prediction == 1 else "Not Eligible for Hostel"
        return {"prediction": result}

    except Exception as e:
        return {"error": str(e)}
