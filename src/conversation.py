class Conversation:
    def __init__(self):
        self.user_messages = []
        self.bot_messages = []

    def add_user_message(self, text):
        self.user_messages.append(text)

    def add_bot_message(self, text):
        self.bot_messages.append(text)

    def full_history(self):
        return self.user_messages + self.bot_messages
