from datetime import datetime


class ChatBot:
    def __init__(self, name):
        self.name = name
        self.history = []

    def add_message(self, role, content):
        message = {
            "role": role,
            "content": content,
            "timestamp": datetime.now()
        }

        self.history.append(message)

    def get_reply(self, message):
        text = message.lower()

        if "hello" in text or "hi" in text:
            reply = "Hello! How can I help you?"

        elif "name" in text:
            reply = f"My name is {self.name}"

        elif "python" in text:
            reply = "Python is a programming language"

        elif "bye" in text:
            reply = "Goodbye!"

        else:
            reply = "Sorry, I don't understand"

        self.add_message("user", message)
        self.add_message("bot", reply)

        return reply

    def show_history(self):
        for message in self.history:
            print(message)


bot = ChatBot("OOP Bot")

print(bot.get_reply("Hello"))
print(bot.get_reply("What is Python?"))

bot.show_history()