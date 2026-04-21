from utils.kelly import kelly_fraction
from utils.logger import logger

class RiskAgent:

    def evaluate(self, prediction):
        logger.info("Calculating risk")

        p = prediction["confidence"]
        b = 1  # assume 1:1 odds

        kelly = kelly_fraction(p, b)

        return {
            "kelly_fraction": max(0, kelly),
            "bet_size": round(kelly * 100, 2)
        }