from dataclasses import dataclass
from datetime import datetime


@dataclass
class Message:
    role: str
    content: str
    timestamp: datetime


class ChatBot:
    def __init__(self):
        self.history = []

    def add_message(self, role, content):
        message = Message(
            role,
            content,
            datetime.now()
        )

        self.history.append(message)

    def show_history(self):
        for message in self.history:
            print(message)


bot = ChatBot()

bot.add_message("user", "Hello")
bot.add_message("bot", "Hi! How can I help?")

bot.show_history()