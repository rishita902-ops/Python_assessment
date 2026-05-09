# File Processing Program
# Counts total words, lines, and characters in a text file
# Handles file not found errors

def file_statistics(filename):
    try:
        with open(filename, 'r') as file:
            content = file.read()

            # Count lines
            lines = content.splitlines()
            line_count = len(lines)

            # Count words
            words = content.split()
            word_count = len(words)

            # Count characters
            char_count = len(content)

            # Display results
            print("File Statistics:")
            print("Total Lines:", line_count)
            print("Total Words:", word_count)
            print("Total Characters:", char_count)

    except FileNotFoundError:
        print("Error: File not found.")
    except Exception as e:
        print("An error occurred:", e)


# Main Program
filename = input("Enter the file name: ")
file_statistics(filename)