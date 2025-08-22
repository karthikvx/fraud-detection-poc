from fastapi import FastAPI, HTTPException
from redis import Redis
from .schemas import Transaction
from .utils.caching import cache_result, get_cached_result
import joblib
import os

# Load pre-trained ML model
MODEL_PATH = "src/models/fraud_detection_model.pkl"
model = joblib.load(MODEL_PATH) if os.path.exists(MODEL_PATH) else None

# Initialize Redis client
redis_client = Redis(host='redis', port=6379, db=0)

app = FastAPI()

@app.post("/detect_fraud/")
async def detect_fraud(transaction: Transaction):
    if not model:
        raise HTTPException(status_code=503, detail="Model not loaded")

    # Check if result is cached
    cache_key = f"fraud:{transaction.user_id}:{transaction.timestamp}"
    cached_result = get_cached_result(redis_client, cache_key)
    if cached_result is not None:
        return {"is_fraud": cached_result}

    # Feature extraction (example)
    features = [
        transaction.amount,
        transaction.hour_of_day,  # Assuming this is part of the transaction data
        len(transaction.merchant),
    ]

    # Predict using ML model
    prediction = model.predict([features])[0]
    is_fraud = bool(prediction)

    # Cache result for 24 hours (86400 seconds)
    cache_result(redis_client, cache_key, is_fraud, expire=86400)

    return {"is_fraud": is_fraud}

@app.get("/health/")
async def health_check():
    return {"status": "healthy"}
