# backend/train_model.py
# Small script to create a dummy LightGBM model trained on synthetic data.
import numpy as np
import joblib
from sklearn.ensemble import GradientBoostingRegressor
import os
rng = np.random.RandomState(42)

# generate synthetic "market" samples: features [price, atr] -> future price
n = 2000
price = 1.0 + rng.randn(n) * 0.01
atr = np.abs(rng.randn(n)) * 0.001 + 0.0005
# target: next price = price + small noise correlated with atr
target = price + (rng.randn(n) * atr * 2)

X = np.vstack([price, atr]).T
model = GradientBoostingRegressor(n_estimators=100, max_depth=4, random_state=42)
model.fit(X, target)
out_dir = os.path.join(os.path.dirname(__file__), "..")
joblib.dump(model, os.path.join(out_dir, "model.joblib"))
print("Saved model.joblib to", os.path.join(out_dir, "model.joblib"))
