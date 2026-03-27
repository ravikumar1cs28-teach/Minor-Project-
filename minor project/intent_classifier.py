from data import INTENT_KEYWORDS

class IntentClassifier:

    def predict_intent(self, text):
        for intent, keywords in INTENT_KEYWORDS.items():
            for word in keywords:
                if word in text:
                    return intent
        return "unknown"