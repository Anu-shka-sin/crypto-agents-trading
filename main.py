from agents.search_agent import SearchAgent
from agents.data_agent import DataAgent
from agents.prediction_agent import PredictionAgent
from agents.risk_agent import RiskAgent
from agents.feedback_agent import FeedbackAgent
from config import ASSETS

def run():

    search_agent = SearchAgent()
    data_agent = DataAgent()
    prediction_agent = PredictionAgent()
    risk_agent = RiskAgent()
    feedback_agent = FeedbackAgent()

    for asset in ASSETS:

        print(f"\n=== Processing {asset} ===")

        data = data_agent.get_data(asset)

        markets = search_agent.fetch_markets(asset)

        data = data_agent.get_data(asset)

        prediction = prediction_agent.predict(data)

        risk = risk_agent.evaluate(prediction)

        feedback = feedback_agent.update({"success": True})

        print("Markets:", markets)
        print("Prediction:", prediction)
        print("Risk:", risk)
        print("Feedback:", feedback)


if __name__ == "__main__":
    run()