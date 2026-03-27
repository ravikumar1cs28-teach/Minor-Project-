from preprocessor import TextPreprocessor
from intent_classifier import IntentClassifier

def main():
    preprocessor = TextPreprocessor()
    classifier = IntentClassifier()

    test_messages = [
        "plz tell me exam date",
        "portal is not working wtf",
        "thanks bro for help",
        "help me asap"
    ]

    for msg in test_messages:
        processed = preprocessor.preprocess(msg)
        intent = classifier.predict_intent(processed)

        print("\n--------------------------")
        print("Original:", msg)
        print("Processed:", processed)
        print("Intent:", intent)

if __name__ == "__main__":
    main()