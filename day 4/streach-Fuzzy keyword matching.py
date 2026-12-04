rules = {
    "hello": "Hi there!",
    "python": "Python is awesome!",
    "help": "How can I help?"
}

user = input("You: ").lower()

for keyword, reply in rules.items():
    if keyword in user:
        print("Bot:", reply)
        break
else:
    print("Bot: Sorry, I don't understand.")