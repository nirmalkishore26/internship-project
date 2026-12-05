from abc import ABC, abstractmethod


class Responder(ABC):

    @abstractmethod
    def get_reply(self, message):
        pass


class KeywordResponder(Responder):

    def get_reply(self, message):
        text = message.lower()

        if "hello" in text:
            return "Hello!"

        elif "python" in text:
            return "Python is awesome!"

        return None


class FallbackResponder(Responder):

    def get_reply(self, message):
        return "Sorry, I don't understand."


class ChatBot:
    def __init__(self, responders):
        self.responders = responders

    def get_reply(self, message):
        for responder in self.responders:
            reply = responder.get_reply(message)

            if reply is not None:
                return reply


bot = ChatBot([
    KeywordResponder(),
    FallbackResponder()
])

print(bot.get_reply("Hello"))
print(bot.get_reply("Tell me about Python"))
print(bot.get_reply("How are you?"))