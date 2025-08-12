from fastapi import FastAPI
from pydantic import BaseModel
from symptom_logic import get_recommendation

app = FastAPI()

class SymptomRequest(BaseModel):
    symptom: str

class RecommendationResponse(BaseModel):
    care_type: str
    message: str

@app.post("/recommend", response_model=RecommendationResponse)
def recommend_care(data: SymptomRequest):
    care_type, message = get_recommendation(data.symptom)
    return {"care_type": care_type, "message": message}
