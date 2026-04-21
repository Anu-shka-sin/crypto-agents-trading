import numpy as np
from utils.logger import logger

class PredictionAgent:

    def predict(self, df):
        logger.info("Running prediction")

        prices = df["price"].values

        # simple momentum strategy
        recent_trend = np.mean(np.diff(prices[-50:]))

        if recent_trend > 0:
            return {"direction": "UP", "confidence": 0.65}
        else:
            return {"direction": "DOWN", "confidence": 0.60}