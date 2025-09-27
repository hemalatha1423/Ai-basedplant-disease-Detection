from flask import Flask, render_template, request, jsonify
import numpy as np
from io import BytesIO
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import json
import os

app = Flask(__name__)

# Paths
MODEL_PATH = "plant_disease_model.h5"
CLASS_INDEX_PATH = "class_indices.json"

# Load model and class labels
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Model file not found at {MODEL_PATH}")
if not os.path.exists(CLASS_INDEX_PATH):
    raise FileNotFoundError(f"Class indices JSON not found at {CLASS_INDEX_PATH}")

model = load_model(MODEL_PATH)
with open(CLASS_INDEX_PATH) as f:
    class_labels = json.load(f)

# Image size (must match CNN training)
IMG_HEIGHT, IMG_WIDTH = 128, 128

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # Check file in request
        if "file" not in request.files:
            return jsonify({"error": "No file uploaded"})
        file = request.files["file"]
        if file.filename == "":
            return jsonify({"error": "No selected file"})

        try:
            # Convert FileStorage to BytesIO for Keras
            img = image.load_img(BytesIO(file.read()), target_size=(IMG_HEIGHT, IMG_WIDTH))
            img_array = image.img_to_array(img) / 255.0
            img_array = np.expand_dims(img_array, axis=0)

            # Make prediction
            pred = model.predict(img_array)
            class_idx = int(np.argmax(pred))
            predicted = class_labels[str(class_idx)]

            result = {
                "plant": predicted["plant"],
                "disease": predicted["disease"]
            }
            return jsonify(result)

        except Exception as e:
            # Always return JSON even if an error occurs
            return jsonify({"error": str(e)})

    # GET request
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
