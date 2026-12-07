import json
from pathlib import Path


def save_history(history, filename="chat_history.json"):
    path = Path(__file__).parent / filename

    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(history, file, indent=4)

        print("History saved successfully.")

    except OSError as error:
        print("Error saving history:", error)


def load_history(filename="chat_history.json"):
    path = Path(__file__).parent / filename

    if not path.exists():
        print("History file not found. Starting new chat.")
        return []

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError:
        print("Corrupted JSON file. Starting fresh.")
        return []

    except OSError as error:
        print("Error reading history:", error)
        return []


if __name__ == "__main__":

    history = [
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "Hi!"}
    ]

    save_history(history)

    loaded_history = load_history()

    print(loaded_history)