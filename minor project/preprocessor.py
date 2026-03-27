import re

SLANG_MAP = {
    "plz": "please",
    "u": "you",
    "wtf": "what the hell",
    "asap": "as soon as possible",
    "bro": "brother"
}

class TextPreprocessor:

    def clean_text(self, text):
        text = text.lower()
        text = re.sub(r'[^\w\s]', '', text)
        return text

    def replace_slang(self, text):
        words = text.split()
        new_words = [SLANG_MAP.get(word, word) for word in words]
        return " ".join(new_words)

    def preprocess(self, text):
        text = self.clean_text(text)
        text = self.replace_slang(text)
        return text