
from fastapi import FastAPI, File, UploadFile, HTTPException
from PIL import Image
import tensorflow as tf
import numpy as np
import io
from fastapi.responses import HTMLResponse
from pathlib import Path

# Initialize FastAPI
app = FastAPI(
    title="Deepfake Detection API",
    description="CNN-based Real and Fake Image Detection",
    version="1.0"
)

# Load trained model
model = tf.keras.models.load_model(
    "deepfake_classifier10.keras"
)

IMG_SIZE = 200

# Home endpoint
@app.get("/", response_class=HTMLResponse)
async def home():
    html_path = Path(__file__).resolve().parent / "index.html"
    return HTMLResponse(content=html_path.read_text(encoding="utf-8"))


# Health check
@app.get("/health")
def health():
    return {"status": "healthy"}


# Image prediction endpoint
@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    # Validate image
    if file.content_type not in [
        "image/jpeg",
        "image/png",
        "image/webp"
    ]:
        raise HTTPException(
            status_code=400,
            detail="Please upload a valid image"
        )

    try:
        # Read uploaded image
        contents = await file.read()

        image = Image.open(
            io.BytesIO(contents)
        ).convert("RGB")

        # Resize image
        image = image.resize(
            (IMG_SIZE, IMG_SIZE)
        )

        # Convert to array
        image_array = np.array(image)

        # Normalize
        image_array = image_array / 255.0

        # Add batch dimension
        image_array = np.expand_dims(
            image_array,
            axis=0
        )

        # Prediction
        prediction = model.predict(
            image_array,
            verbose=0
        )

        probability = float(prediction[0][0])

        # Your labels: Fake = 0, Real = 1
        if probability >= 0.5:
            result = "REAL"
            confidence = probability * 100
        else:
            result = "FAKE"
            confidence = (1 - probability) * 100

        return {
            "prediction": result,
            "confidence": round(confidence, 2),
            "real_probability": round(probability, 4),
            "fake_probability": round(1 - probability, 4)
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )