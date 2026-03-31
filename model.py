from PIL import Image
import io
import numpy as np

def predict_food(image_bytes):
    # Convert image
    image = Image.open(io.BytesIO(image_bytes)).resize((64, 64))
    arr = np.array(image)

    # Simple feature extraction (brightness + color)
    avg_color = arr.mean()

    # Heuristic classification
    if avg_color > 180:
        return "Salad", 100
    elif avg_color > 130:
        return "Roti", 120
    elif avg_color > 100:
        return "Burger", 280
    else:
        return "Pizza", 320