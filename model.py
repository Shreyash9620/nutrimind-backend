from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def predict_food(image_bytes):
    with open("temp.jpg", "wb") as f:
        f.write(image_bytes)

    results = model("temp.jpg")

    if len(results[0].boxes.cls) == 0:
        return "Unknown Food", 200

    class_id = int(results[0].boxes.cls[0])
    label = results[0].names[class_id]

    calorie_map = {
        "pizza": 320,
        "burger": 280,
        "sandwich": 250,
        "hot dog": 290,
        "cake": 350,
        "donut": 260,
        "banana": 100,
        "apple": 80
    }

    if label == "donut":
        # Likely misclassification for Indian flatbread
        label = "Roti"
        calories = 120

    elif label not in calorie_map:
        label = "Indian Meal"
        calories = 220

    else:
        calories = calorie_map[label]

    return label, calories