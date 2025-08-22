import string

print("---------------ASSIGNMENT 1---------------")

# Q1. First, middle, last char string
s = input("Enter a string: ")
print("New string:", s[0] + s[len(s)//2] + s[-1])

# Q2. Character count
s = input("Enter a string: ")
print({ch: s.count(ch) for ch in set(s)})

# Q3. Reverse string
print("Reversed:", input("Enter a string: ")[::-1])

# Q4. Split by hyphen
print("Split parts:", input("Enter hyphen string: ").split("-"))

# Q5. Remove punctuation
print("Clean:", input("Enter string: ").translate(str.maketrans("", "", string.punctuation)))

# Q6. Amicable numbers
def div_sum(n): return sum(i for i in range(1, n) if n % i == 0)
a, b = int(input("Enter 1st num: ")), int(input("Enter 2nd num: "))
print("Amicable" if div_sum(a) == b and div_sum(b) == a else "Not Amicable")

# Q7. Perfect squares in range
start, end = int(input("Start: ")), int(input("End: "))
sq = [i for i in range(start, end+1) if int(i**0.5)**2 == i and sum(map(int, str(i))) < 10]
print("Perfect Squares:", sq)

# Q8. Armstrong check
n = int(input("Enter num: "))
p = len(str(n))
print("Armstrong" if sum(int(d)**p for d in str(n)) == n else "Not Armstrong")

print("---------------COMPLETE---------------")
