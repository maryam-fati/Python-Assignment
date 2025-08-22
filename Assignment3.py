# - Assignment 1 -
# Program: List all words with vowels in them

print(" Assignment 1 -")
print("Program to list all words with vowels in them")

text_1 = "The quick brown fox jumps over the lazy dog"

# Split text into words
word_list = text_1.split()

# Define vowels
vowel_chars = "aeiouAEIOU"

# Select words containing vowels
words_with_vowel = [w for w in word_list if any(v in w for v in vowel_chars)]

# Print result
print("Words with vowels:")
print(words_with_vowel)


# - Assignment 2 -
# Program: Store nouns in a list

print("- Assignment 2 -")

text_2 = "Hamza has a cat. The cat likes milk. Hamza plays with the cat."

# Nouns identified manually
nouns_list = ["Hamza", "cat", "milk"]

print("List of Nouns in the Story:")
print(nouns_list)


# - Assignment 2-b -
# Program: Store nouns and numbers, keep numbers in nested list

print("- Assignment 2-b -")

text_3 = """Once upon a time, there was a king who ruled a kingdom. 
The kingdom had 2 castles and 3 beautiful gardens. 
The king had a son and a daughter. 
They lived happily with the people of the land."""

# Extracted nouns (manual for assignment)
noun_elements = ["time", "king", "kingdom", "castles", "gardens", "son", "daughter", "people", "land"]

# Extracted numbers manually
number_list = [2, 3]

# Add numbers as nested list
combined_list = noun_elements.copy()
combined_list.append(number_list)

print("List with nouns and nested numbers list:")
print(combined_list)


# - Assignment 3-a 
# Program: Store nouns in a Tuple

print("- Assignment 3-a ")

text_4 = """
Maryam has a shirt. She went to the park with her friend Hamza. 
They saw a dog and a ball in the garden.
"""

# Tuple of nouns
nouns_tuple = ("Maryam", "shirt", "park", "friend", "Hamza", "dog", "ball", "garden")

print("Nouns in the story (Tuple):")
print(nouns_tuple)


# - Assignment 3-b -
# Program: Create tuple with nouns + nested tuple for numbers

print("- Assignment 3-b -")

text_5 = "Hamza has 2 shirts and 3 perfumes. He went to the party with his friend."

# Manually extracted nouns
manual_nouns = ("Hamza", "shirts", "perfumes", "party", "friend")

# Extract numbers from story
story_numbers = [int(w) for w in text_5.split() if w.isdigit()]

# Combine nouns with numbers (nested tuple)
final_noun_tuple = manual_nouns + (tuple(story_numbers),)

print("All Nouns in Story (Tuple):", final_noun_tuple)


# - Assignment 4 -
# Program: Create a Set of nouns + nested Set of numbers

print("- Assignment 4 -")

text_6 = "Maryam has 2 cats and 3 dogs. She lives in a house with 1 garden."

# Nouns (manual)
noun_set = {"Maryam", "cats", "dogs", "house", "garden"}

# Extract numbers
num_set = {int(w) for w in text_6.split() if w.isdigit()}

# Add numbers as a nested frozenset
story_data_set = noun_set.copy()
story_data_set.add(frozenset(num_set))

print("Story Noun Set with Nested Numbers Set:")
print(story_data_set)


# - Assignment no 2 -
# Program: Store nouns in a Dictionary

print("- Assignment no 2 -")

# Story: "Hamza has 2 cats and 1 dog. He lives in a house with his family."

nouns_dict = {
    "person": "Hamza",
    "animals": ["cats", "dog"],
    "place": "house",
    "people": "family",
    "numbers": {   # Nested dictionary
        "cats": 2,
        "dog": 1
    }
}

print("Dictionary with nouns:")
print(nouns_dict)

print("\nNouns only (excluding numbers):")
for key, val in nouns_dict.items():
    if key != "numbers":
        print(f"{key}: {val}")

print("\nNumbers (nested dictionary):")
print(nouns_dict["numbers"])


#  Assignment 2 Using List with Nouns 
# Program: Store nouns in a List

print(" Assignment 2 Using List with Nouns-")

text_7 = """
Hamza and Maryam went to the market. 
They bought chocolate, brownie, and bananas. 
Maryam also purchased 2 shirts and 1 perfume.
"""

# Extracted nouns
noun_items = [
    "Hamza",
    "Maryam",
    "market",
    "chocolate",
    "brownie",
    "bananas",
    "shirts",
    "perfume"
]

print("List of nouns in the story:")
print(noun_items)


print("- ASSIGNMENT COMPLETE -")
