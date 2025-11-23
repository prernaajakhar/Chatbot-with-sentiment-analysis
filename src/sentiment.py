from textblob import TextBlob

def analyze_sentence_sentiment(text: str):
    """Return polarity and label for a single statement."""
    polarity = TextBlob(text).sentiment.polarity
    label = "Positive" if polarity > 0 else "Negative" if polarity < 0 else "Neutral"
    return polarity, label

def analyze_conversation_sentiment(messages: list):
    """Aggregate full conversation sentiment."""
    full_text = " ".join(messages)
    polarity = TextBlob(full_text).sentiment.polarity
    label = "Positive" if polarity > 0 else "Negative" if polarity < 0 else "Neutral"
    return polarity, label
