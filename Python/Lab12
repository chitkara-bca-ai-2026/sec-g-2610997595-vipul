# Lab 12 - Document Analysis System

# Taking input from the user
sentence = input("Enter a sentence: ")

# Initialize counters
words = len(sentence.split())
vowels = 0
consonants = 0
digits = 0
spaces = 0
special = 0

# Analyze each character
for char in sentence:

    if char.lower() in "aeiou":
        vowels += 1

    elif char.isalpha():
        consonants += 1

    elif char.isdigit():
        digits += 1

    elif char == " ":
        spaces += 1

    else:
        special += 1

# Calculate total characters and letters
total_characters = len(sentence)
total_letters = vowels + consonants

# Calculate vowel percentage
if total_letters > 0:
    vowel_percentage = (vowels / total_letters) * 100
else:
    vowel_percentage = 0

# Display report
print("\n========================================")
print("         DOCUMENT ANALYSIS REPORT")
print("========================================")

print("Sentence:", sentence)
print("Total characters:", total_characters)

print("\n--- Character Breakdown ---")

print("Words:", words)
print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Spaces:", spaces)
print("Special characters:", special)

print("\n--- Summary ---")

print("Total letters:", total_letters)
print(f"Vowel percentage: {vowel_percentage:.1f}%")

print("\n========================================")
print("Analysis Complete!")
print("========================================")
