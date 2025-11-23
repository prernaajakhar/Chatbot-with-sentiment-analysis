from chatbot import Chatbot
from conversation import Conversation
from sentiment import analyze_sentence_sentiment, analyze_conversation_sentiment

def run_chatbot():
    bot = Chatbot()
    convo = Conversation()

    print("Chatbot started. Type 'exit' to finish.\n")

    while True:
        user_msg = input("You: ")

        if user_msg.lower() == "exit":
            break

        convo.add_user_message(user_msg)

        polarity, label = analyze_sentence_sentiment(user_msg)
        print(f"→ Sentiment: {label}")

        bot_reply = bot.respond(user_msg)
        print("Bot:", bot_reply)
        convo.add_bot_message(bot_reply)

    # Final Conversation-Level Sentiment
    print("\n--- FINAL SENTIMENT ANALYSIS ---")
    polarity, label = analyze_conversation_sentiment(convo.user_messages)

    print(f"Overall conversation sentiment: {label}")

if __name__ == "__main__":
    run_chatbot()
