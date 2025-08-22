# -------------------- LIST OPERATIONS --------------------

# 1. Function to find the largest number in a list
def get_largest(values):
    largest_val = values[0]
    for val in values:
        if val > largest_val:
            largest_val = val
    return largest_val

# Example usage
list1 = [12, 35, 9, 56, 24]
print("Numbers:", list1)
print("1. Largest number:", get_largest(list1))


# 2. Function to find the second largest number
def get_second_largest(values):
    max1 = max2 = float('-inf')
    for val in values:
        if val > max1:
            max2 = max1
            max1 = val
        elif val > max2 and val != max1:
            max2 = val
    return max2

print("2. Second largest number:", get_second_largest(list1))


# 3. Function to find largest even and odd numbers in a list
def get_largest_even_odd(values):
    max_even, max_odd = float('-inf'), float('-inf')
    for val in values:
        if val % 2 == 0 and val > max_even:
            max_even = val
        elif val % 2 != 0 and val > max_odd:
            max_odd = val
    return max_even, max_odd

list2 = [12, 35, 9, 56, 24, 87, 45]
big_even, big_odd = get_largest_even_odd(list2)
print("3. Largest Even:", big_even)
print("   Largest Odd:", big_odd)


# 4. Function to calculate average of a list
def get_average(values):
    return sum(values) / len(values)

# 5. Function to count occurrences of an element
def count_item(values, element):
    return values.count(element)

# 6. Function to remove duplicates
def remove_dupes(values):
    return list(set(values))

# 7. Function to find element that appears odd number of times
def find_odd_repeat(values):
    result = 0
    for val in values:
        result ^= val
    return result

# 8. Function to get union of two lists
def get_union(list_a, list_b):
    return list(set(list_a) | set(list_b))

# 9. Function to swap first and last elements
def swap_first_last(values):
    if len(values) < 2:
        return values
    values[0], values[-1] = values[-1], values[0]
    return values

# 10. Function to get the longest word and its length
def get_longest_word(words):
    longest = max(words, key=len)
    return longest, len(longest)

# 11. Function to generate random list
import random
def make_random_list(size):
    return [random.randint(1, 20) for _ in range(size)]


# -------------------- LIST TESTING --------------------
nums_sample = [12, 35, 9, 56, 24, 87, 45, 24, 35, 9]
words_sample = ["apple", "banana", "cherry", "watermelon"]

print("4. Average of list:", get_average(nums_sample))
print("5. Occurrences of 24:", count_item(nums_sample, 24))
print("6. Remove duplicates:", remove_dupes(nums_sample))
print("7. Odd occurring element:", find_odd_repeat([1, 2, 3, 2, 3, 1, 3]))
print("8. Union of two lists:", get_union([1, 2, 3], [3, 4, 5]))
print("9. Swap first and last:", swap_first_last(nums_sample.copy()))
print("10. Longest word:", get_longest_word(words_sample))
print("11. Random list:", make_random_list(10))



# -------------------- DICTIONARY OPERATIONS --------------------

# 1. Check if a key is in dictionary
def has_key(data, key):
    return key in data

# 2. Add a new key-value pair
def add_item(data, key, value):
    data[key] = value
    return data

# 3. Get sum of all values
def sum_values(data):
    return sum(data.values())

# 4. Multiply all values
def multiply_values(data):
    result = 1
    for val in data.values():
        result *= val
    return result

# 5. Make dict of number and its square
def square_dict(n):
    return {x: x*x for x in range(1, n+1)}

# 6. Merge two dictionaries
def merge_dicts(dict1, dict2):
    combined = dict1.copy()
    combined.update(dict2)
    return combined


# -------------------- DICTIONARY TESTING --------------------
my_dict = {"a": 10, "b": 20, "c": 30}

print("\n--- Dictionary Examples ---")
print("1. Key exists:", has_key(my_dict, "b"))
print("2. After adding:", add_item(my_dict.copy(), "d", 40))
print("3. Sum of values:", sum_values(my_dict))
print("4. Multiply values:", multiply_values(my_dict))
print("5. Squares dict:", square_dict(5))
print("6. Merged dict:", merge_dicts({"x": 1, "y": 2}, {"z": 3, "w": 4}))



# -------------------- TUPLE OPERATIONS --------------------

# 1. Create list of tuples with number and its square
def num_square_pairs(start, end):
    return [(n, n**2) for n in range(start, end+1)]

print("\n--- Tuple Examples ---")
print("List of (Number, Square):", num_square_pairs(1, 5))


# 2. Filter USN tuples in range
def filter_usn(prefix, low, high, numbers):
    return [(prefix + str(num), num) for num in numbers if low <= num <= high]

# Example
usn_vals = [101, 102, 103, 104, 105, 110, 120]
filtered_usns = filter_usn("USN", 102, 110, usn_vals)
print("Filtered USN Tuples:", filtered_usns)
