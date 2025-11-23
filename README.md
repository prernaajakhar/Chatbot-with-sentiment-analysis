# Chatbot with Sentiment Analysis

## Overview
This project implements a simple chatbot capable of:
- Maintaining full conversation history
- Performing sentiment analysis on the entire conversation (Tier 1 - mandatory)
- Performing sentiment analysis on each user message individually (Tier 2 - optional credit)

## How to Run
1. Install dependencies:

pip install -r requirements.txt

2. Run the program:
python src/main.py


## Technologies Used
- Python
- TextBlob for sentiment analysis

## Sentiment Logic
Sentiment is computed using TextBlob polarity scores:
- Polarity > 0 → Positive
- Polarity < 0 → Negative
- Polarity == 0 → Neutral

Tier 1:
- All user messages are combined into one text block.
- Overall sentiment is calculated from the full conversation.

Tier 2:
- Each user message is analyzed individually.
- The polarity score and label are displayed immediately.

## Tier 2 Status
✔ Implemented  
Each message shows its sentiment label.  
The overall sentiment is also displayed at the end.

## Bonus / Enhancements (Optional)
- Add mood trend detection
- Add improved NLP-based responses
- Add tests under `/tests` directory

