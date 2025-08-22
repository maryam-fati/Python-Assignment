#  Question 1: Celsius → Fahrenheit
# Formula: (°C × 9/5) + 32 = °F
temp_c = float(input("Enter temperature in Celsius: "))
temp_f = (temp_c * 9 / 5) + 32
print("Temperature in Fahrenheit:", temp_f)

#  Question 2: Area of Rectangle
len_rect = float(input("\nEnter length: "))
wid_rect = float(input("Enter width: "))
rect_area = len_rect * wid_rect
print("Area of Rectangle:", rect_area)

#  Question 3: Compound Interest
# Formula: CI = P * (1 + R/100)^T - P
principal = float(input("\nEnter Principal: "))
rate = float(input("Enter Rate of Interest: "))
time = float(input("Enter Time (years): "))

compound_interest = principal * (1 + rate / 100) ** time - principal
print("Compound Interest:", compound_interest)

#  Question 4: Perimeter of Rectangle
l = float(input("\nEnter length: "))
w = float(input("Enter width: "))
rect_perimeter = 2 * (l + w)
print("Perimeter of Rectangle:", rect_perimeter)

#  Question 5: Average of 3 Numbers
x = float(input("\nEnter first number: "))
y = float(input("Enter second number: "))
z = float(input("Enter third number: "))
average_val = (x + y + z) / 3
print("Average:", average_val)

#  Question 6: Square and Cube of a Number
val = float(input("\nEnter a number: "))
print("Square:", val ** 2)
print("Cube:", val ** 3)

#  Question 7: Distribute Candies
total_candies = int(input("\nEnter number of candies: "))
total_students = int(input("Enter number of students: "))

candies_each = total_candies // total_students
remaining_candies = total_candies % total_students

print("Each student gets:", candies_each)
print("Candies left:", remaining_candies)

#  Question 8: Profit or Loss
cp = float(input("\nEnter Cost Price: "))
sp = float(input("Enter Selling Price: "))

if sp > cp:
    print("Profit:", sp - cp)
elif sp < cp:
    print("Loss:", cp - sp)
else:
    print("No Profit No Loss")

#  Question 9: Marks and Percentage (5 subjects)
subject_marks = []
for sub in range(5):
    subject_marks.append(float(input(f"Enter marks of subject {sub+1}: ")))

marks_total = sum(subject_marks)
marks_percentage = (marks_total / 500) * 100
marks_average = marks_total / 5

print("\nTotal Marks:", marks_total)
print("Percentage:", marks_percentage)
print("Average:", marks_average)

#  Question 10: Salary Calculator
# HRA = 20% of basic, DA = 15% of basic
basic_salary = float(input("\nEnter Basic Salary: "))
hra = 0.20 * basic_salary
da = 0.15 * basic_salary
gross_salary = basic_salary + hra + da

print("HRA:", hra)
print("DA:", da)
print("Total Salary:", gross_salary)

#  Question 11: Age in Months and Days
age_years = int(input("\nEnter your age in years: "))
age_months = age_years * 12
age_days = age_years * 365  # approx (ignores leap years)

print("Age in months:", age_months)
print("Age in days:", age_days)

#  Question 12: Currency Converter (USD → PKR)
usd_amount = float(input("\nEnter amount in USD: "))
exchange_rate = 280  # fixed conversion rate
pkr_amount = usd_amount * exchange_rate
print("Amount in PKR:", pkr_amount)

#  Question 13: Sum of N Natural Numbers
# Formula: n(n+1)/2
num_n = int(input("\nEnter n: "))
sum_n = num_n * (num_n + 1) // 2
print("Sum of first", num_n, "natural numbers:", sum_n)

#  Question 14: Percentage of Correct Answers
questions_total = int(input("\nEnter total questions: "))
correct_ans = int(input("Enter correct answers: "))
score_percentage = (correct_ans / questions_total) * 100
print("Percentage Score:", score_percentage, "%")

#  Question 15: Speed = Distance / Time
dist = float(input("\nEnter distance (km): "))
time_hr = float(input("Enter time (hours): "))
speed_val = dist / time_hr
print("Speed:", speed_val, "km/hr")

# Question 16: BMI Calculator
# Formula: BMI = weight / (height^2)
weight_kg = float(input("\nEnter weight (kg): "))
height_m = float(input("Enter height (m): "))
bmi_val = weight_kg / (height_m ** 2)
print("BMI:", bmi_val)

#  Question 17: Convert Minutes → Hours
mins = int(input("\nEnter minutes: "))
hrs = mins // 60
extra_mins = mins % 60
print(mins, "minutes =", hrs, "hours", extra_mins, "minutes")
