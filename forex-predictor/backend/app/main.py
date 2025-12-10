# backend/app/main.py
from fastapi import FastAPI
from pydantic import BaseModel
import datetime, os, joblib, numpy as np

app = FastAPI(title="ForexPredictAPI")

class PredictRequest(BaseModel):
    symbol: str
    timeframe: str

class PredictResponse(BaseModel):
    symbol: str
    timeframe: str
    timestamp: str
    side: str
    entry: float
    tp: float
    sl: float
    confidence: float

# Try load a pretrained model if exists; otherwise fall back to a simple heuristic
MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "model.joblib")
model = None
if os.path.exists(MODEL_PATH):
    try:
        model = joblib.load(MODEL_PATH)
    except Exception as e:
        model = None

def mock_atr(price: float) -> float:
    return max(0.0005, price * 0.0012)

@app.get("/health")
async def health():
    return {"status":"ok", "time": datetime.datetime.utcnow().isoformat()+"Z"}

@app.post("/predict", response_model=PredictResponse)
async def predict(req: PredictRequest):
    # In production: get real latest price from market data API
    # Here: construct a deterministic pseudo-latest-price from symbol hash for reproducibility
    seed = sum(ord(c) for c in req.symbol)
    latest_price = 1.1000 + (seed % 500) / 100000.0

    # If model exists, use it (expects features: [price, atr] shape (n,2))
    atr = mock_atr(latest_price)
    predicted_price = None
    if model is not None:
        try:
            X = np.array([[latest_price, atr]])
            pred = model.predict(X)
            predicted_price = float(pred[0])
        except Exception:
            predicted_price = latest_price
    else:
        # simple heuristic: small move proportional to last digit
        predicted_price = latest_price + ((seed % 11) - 5) * 0.0001

    side = "long" if predicted_price > latest_price else "short"
    entry = round(latest_price, 5)
    reward_atr = 2.0
    risk_atr = 1.0
    if side == "long":
        tp = round(latest_price + reward_atr*atr, 5)
        sl = round(latest_price - risk_atr*atr, 5)
    else:
        tp = round(latest_price - reward_atr*atr, 5)
        sl = round(latest_price + risk_atr*atr, 5)

    confidence = min(0.99, max(0.01, abs(predicted_price - latest_price) / (3*atr)))
    return PredictResponse(
        symbol=req.symbol,
        timeframe=req.timeframe,
        timestamp=datetime.datetime.utcnow().isoformat()+"Z",
        side=side,
        entry=entry,
        tp=tp,
        sl=sl,
        confidence=round(confidence, 3)
    )
