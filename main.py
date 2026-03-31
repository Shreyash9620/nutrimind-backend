from fastapi import FastAPI, UploadFile, File
from model import predict_food
from recommender import get_recommendation, user_history

app = FastAPI()

@app.get("/")
def home():
    return {"message": "NutriMind AI Running"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    contents = await file.read()
    food, calories = predict_food(contents)
    recommendation = get_recommendation(food, calories)

    return {
        "food": food,
        "calories": calories,
        "recommendation": recommendation
    }

@app.get("/health-score")
def health_score():
    if len(user_history) == 0:
        return {"health_score": 100}

    total = sum([x["calories"] for x in user_history])
    avg = total / len(user_history)

    score = max(0, 100 - int(avg / 3))

    return {"health_score": score}

@app.get("/daily-tip")
def daily_tip():
    tips = [
        "Drink more water today 💧",
        "Increase protein intake 🍗",
        "Avoid late night eating 🌙",
        "Add more vegetables 🥦"
    ]
    import random
    return {"tip": random.choice(tips)}