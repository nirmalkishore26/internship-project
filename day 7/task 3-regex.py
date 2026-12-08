
import re

text = """
Contact: nirmal@gmail.com
Phone: 9876543210
Date: 08-12-2026
Another email: nirmal123@yahoo.com
"""


# Extract emails
emails = re.findall(r"\w+@\w+\.\w+", text)

# Extract phone numbers
phones = re.findall(r"\b\d{10}\b", text)

# Extract dates
dates = re.findall(r"\d{2}-\d{2}-\d{4}", text)


print("Emails:", emails)
print("Phones:", phones)
print("Dates:", dates)
