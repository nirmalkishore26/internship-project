rules = {
    "hello": "Hi! How can I help?",
    "python": "Python is a programming language.",
    "help": "Ask me about Python.",
    "bye": "Goodbye!"
}

while True:
    user = input("You: ").lower()

    if user == "bye":
        print("Bot: Goodbye!")
        break

    found = False
    for keyword, reply in rules.items():
        if keyword in user:
            print("Bot:", reply)
            found = True
            break

    if not found:
        print("Bot: I don't understand.")