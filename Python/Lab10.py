# Lab 10 - Text Processing Tool

# Display heading
print("========================================")
print("          TEXT PROCESSING TOOL")
print("========================================")

# Accept sentence from user
sentence = input("Enter a sentence: ")

# Processing results
print("\n--- Processing Results ---")

# Character indexing
position = int(input("Enter position for indexing: "))
print(f"Character at position {position} : '{sentence[position]}'")

# String slicing
start = int(input("Enter start index for slicing: "))
end = int(input("Enter end index for slicing: "))

sliced = sentence[start:end]
print(f"Sliced string [{start}:{end}] : '{sliced}'")

# Convert to uppercase
print("Uppercase                  :", sentence.upper())

# Convert to lowercase
print("Lowercase                  :", sentence.lower())

# Replace a word
old_word = input("Enter word to replace: ")
new_word = input("Enter replacement word: ")

replaced = sentence.replace(old_word, new_word)
print("After replace              :", replaced)

# Find length of sentence
print("Length of sentence         :", len(sentence))

print("\n========================================")
print("Analysis Complete!")
print("========================================")
