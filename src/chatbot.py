class Chatbot:
    def respond(self, user_message: str):
        msg = user_message.lower()

        if "hello" in msg or "hi" in msg:
            return "Hey there! How can I help you today?"

        if "sad" in msg or "upset" in msg:
            return "I'm sorry you're feeling that way. Want to talk about it?"

        if "happy" in msg or "good" in msg:
            return "That's great to hear!"

        return "Got it. Tell me more."
