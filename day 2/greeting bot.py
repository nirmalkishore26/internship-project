
name = input("What is your name? ")
mood = input("How are you feeling today? ").lower()

if mood == "happy":
    print(f"That's great, {name}! Keep smiling.")
elif mood == "sad":
    print(f"I'm sorry, {name}. Hope your day gets better.")
elif mood == "tired":
    print(f"Take some rest, {name}.")
else:
    print(f"Nice to hear from you, {name}!")

print(f"Nice talking to you, {name}!")
