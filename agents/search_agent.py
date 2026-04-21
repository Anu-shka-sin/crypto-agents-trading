from utils.logger import logger

class SearchAgent:

    def fetch_markets(self, asset):
        logger.info(f"Fetching markets for {asset}")

        # Mocked response (replace later with real APIs)
        return {
            "polymarket": f"{asset} up/down next 5min",
            "kalshi": f"{asset} prediction market"
        }