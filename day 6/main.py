
import logging

from pathlib import Path
from bot import get_reply
from storage import save_history, load_history

# Save app.log in the same folder as main.py
BASE_DIR = Path(__file__).parent
LOG_FILE = BASE_DIR / "app.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():
    try:
        # Load previous chat history
        history = load_history()

        print("Chatbot v2 - type 'bye' to exit")

        while True:
            user_input = input("You: ")

            if user_input.lower() == "bye":
                print("Bot: Goodbye!")
                break

            reply = get_reply(user_input)
            print("Bot:", reply)

            # Add this conversation to history
            history.append({
                "user": user_input,
                "bot": reply
            })

            # Save history to JSON file
            save_history(history)

    except Exception:
        logging.exception("An error occurred in the chatbot")
        print("Something went wrong. Check app.log")


if __name__ == "__main__":
    main()
