conversation = []

user = input("You: ")
conversation.append({"role": "user", "content": user})

reply = "Hello!"
conversation.append({"role": "assistant", "content": reply})

print(conversation)