from textblob import TextBlob
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SentimentAnalyzer:
    def analyze(self, text):
        analysis = TextBlob(text)
        polarity = analysis.sentiment.polarity
        if polarity > 0: return "Positive 😊"
        elif polarity < 0: return "Negative ☹️"
        return "Neutral 😐"

def main():
    analyzer = SentimentAnalyzer()
    test_texts = ["I love this project!", "This is terrible.", "The weather is cloudy."]
    for text in test_texts:
        print(f"Text: {text} | Sentiment: {analyzer.analyze(text)}")

if __name__ == "__main__":
    main()
