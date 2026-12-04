from collections import Counter

paragraph = input("Enter paragraph: ").lower()
words = paragraph.split()

frequency = Counter(words)

print(frequency.most_common(5))