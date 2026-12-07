
from bot import get_reply
from utils import check_marks


# Test chatbot replies
assert get_reply("hello") == "Hello! How can I help?"
assert get_reply("hi") == "Hi there!"

# Test custom marks validation
assert check_marks(85) == 85

print("All self-checks passed!")
