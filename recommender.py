# def get_recommendation(food, calories):
#     if calories > 250:
#         return "High calorie detected. Consider lighter meal next."
#     else:
#         return "Good choice! Balanced meal."

user_history = []

def log_food(food, calories):
    user_history.append({
        "food": food,
        "calories": calories
    })

def get_recommendation(food, calories):
    log_food(food, calories)

    total = sum([x["calories"] for x in user_history])
    avg = total / len(user_history)

    if calories > 300:
        return "⚠️ High calorie meal detected. Try lighter dinner."
    
    if avg > 250:
        return "📉 Your average intake is high. Consider balanced meals."

    return "✅ Good choice! You're maintaining a healthy pattern."