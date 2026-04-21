from utils.apify_client import fetch_crypto_data
from utils.logger import logger
import pandas as pd

class DataAgent:

    def get_data(self, asset):
        logger.info(f"Fetching data for {asset}")

        raw_data = fetch_crypto_data(asset)

        df = pd.DataFrame(raw_data)

        return df
    