contacts = {}

def contact_book():
    while True:
        action = input("add/search/delete/list/exit: ").lower()

        if action == "add":
            name = input("Name: ")
            phone = input("Phone: ")
            contacts[name] = phone

        elif action == "search":
            name = input("Name: ")
            print(contacts.get(name, "Not found"))

        elif action == "delete":
            name = input("Name: ")
            contacts.pop(name, None)

        elif action == "list":
            print(contacts)

        elif action == "exit":
            break

contact_book()