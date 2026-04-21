from utils.logger import logger

class FeedbackAgent:

    def update(self, result):
        logger.info("Updating feedback loop")

        # simple placeholder
        if result["success"]:
            return "Strategy working"
        else:
            return "Adjust parameters"