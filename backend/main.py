from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI()

model = joblib.load("student_performance_pipeline.pkl")
print(type(model))


class StudentData(BaseModel):
    school: str
    sex: str
    age: int
    address: str
    famsize: str
    Pstatus: str
    Medu: int
    Fedu: int
    Mjob: str
    Fjob: str
    reason: str
    guardian: str
    traveltime: int
    studytime: int
    failures: int
    schoolsup: str
    famsup: str
    paid: str
    activities: str
    nursery: str
    higher: str
    internet: str
    romantic: str
    famrel: int
    freetime: int
    goout: int
    Dalc: int
    Walc: int
    health: int
    absences: int



@app.post("/predict")
def predict_student(student: StudentData):

    data = pd.DataFrame([student.model_dump()])

    prediction = model.predict(data)[0]

    return {
        "prediction": prediction
    }
@app.get("/")
def home():
    return {"message": "Student Performance Prediction API is running"}