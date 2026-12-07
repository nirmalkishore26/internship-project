def get_reply(message):
    message = message.lower()

    rules = {
        "hello": "Hello! How can I help?",
        "hi": "Hi there!",
        "python": "Python is a programming language.",
        "help": "You can ask me about Python.",
        "bye": "Goodbye!"
    }

    for keyword, reply in rules.items():
        if keyword in message:
            return reply

    return "Sorry, I don't understand."