# ==============================
# Python Beginner Task Solutions
# ==============================

# 1. Sum of Two Numbers
print("1. Sum of Two Numbers")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum =", a + b)

print("\n------------------")

# 2. Odd or Even Checker
print("2. Odd or Even Checker")
num = int(input("Enter a number: "))

if num % 2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")

print("\n------------------")

# 3. Factorial Calculation
print("3. Factorial Calculation")
n = int(input("Enter a number: "))

factorial = 1

if n < 0:
    print("Factorial does not exist for negative numbers")
else:
    for i in range(1, n + 1):
        factorial *= i
    print("Factorial =", factorial)

print("\n------------------")

# 4. Fibonacci Sequence
print("4. Fibonacci Sequence")
terms = int(input("How many terms? "))

a, b = 0, 1

print("Fibonacci Series:")

for i in range(terms):
    print(a, end=" ")
    a, b = b, a + b

print("\n\n------------------")

# 5. String Reverse
print("5. String Reverse")
text = input("Enter a string: ")

reversed_text = text[::-1]

print("Reversed String:", reversed_text)

print("\n------------------")

# 6. Palindrome Check
print("6. Palindrome Check")
word = input("Enter a word: ")

if word == word[::-1]:
    print(word, "is a Palindrome")
else:
    print(word, "is NOT a Palindrome")

print("\n------------------")

# 7. Leap Year Check
print("7. Leap Year Check")
year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(year, "is a Leap Year")
else:
    print(year, "is NOT a Leap Year")

print("\n------------------")

# 8. Armstrong Number
print("8. Armstrong Number")
num = int(input("Enter a number: "))

order = len(str(num))
sum_val = 0
temp = num

while temp > 0:
    digit = temp % 10
    sum_val += digit ** order
    temp //= 10

if num == sum_val:
    print(num, "is an Armstrong Number")
else:
    print(num, "is NOT an Armstrong Number")
