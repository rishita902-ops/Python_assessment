# Program to count frequency of words in a paragraph
# and display the most repeated word

# Input paragraph from user
paragraph = input("Enter a paragraph:\n")

# Convert paragraph to lowercase and split into words
words = paragraph.lower().split()

# Create empty dictionary
frequency = {}

# Count frequency of each word
for word in words:
    # Remove punctuation marks
    word = word.strip(".,!?;:'\"()[]{}")

    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

# Display word frequencies
print("\nWord Frequencies:")
for word, count in frequency.items():
    print(word, ":", count)

# Find the most repeated word
max_word = max(frequency, key=frequency.get)

# Display most repeated word
print("\nMost Repeated Word:")
print(max_word, "appeared", frequency[max_word], "times")