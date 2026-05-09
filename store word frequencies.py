# Program to store word frequencies from a text file
# and display the top five most frequently used words

import string

# Dictionary to store word frequencies
word_count = {}

try:
    # Open the text file
    with open("sample.txt", "r") as file:
        text = file.read().lower()

        # Remove punctuation
        text = text.translate(str.maketrans('', '', string.punctuation))

        # Split text into words
        words = text.split()

        # Count frequency of each word
        for word in words:
            if word in word_count:
                word_count[word] += 1
            else:
                word_count[word] = 1

    # Sort words by frequency in descending order
    sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)

    # Display top five words
    print("Top 5 Most Frequently Used Words:\n")

    for word, count in sorted_words[:5]:
        print(f"{word} : {count}")

except FileNotFoundError:
    print("Error: File not found.")