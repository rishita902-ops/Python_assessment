# Python program to check palindrome
# after removing spaces, punctuation,
# and converting to lowercase

import string

# Input string
text = input("Enter a string: ")

# Convert to lowercase
text = text.lower()

# Remove spaces and punctuation
cleaned_text = ""

for ch in text:
    if ch.isalnum():   # Keeps only letters and digits
        cleaned_text += ch

# Check palindrome
if cleaned_text == cleaned_text[::-1]:
    print("The string is a Palindrome.")
else:
    print("The string is not a Palindrome.")