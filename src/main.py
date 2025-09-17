# User Profile Information

user_name = "John Roberts" #stored in string
user_age = 25 #stored in integer
user_height = 1.83 #stored in float
city = "Malasiqui" #stored in string
is_student =True #stored in boolean

# Display user profile information
print() #just a blank line
print("=== USER PROFILE ===")
print() #just a blank line
print(f"Name: {user_name}")
print(f"Age: {user_age}")
print(f"Height: {user_height} in meters")
print(f"City: {city}")
print(f"Student Status: {is_student}")
print() #just a blank line

# Simple Calculator
print()
print("=== SIMPLE CALCULATOR ===")
# Get input from the user using input function
num1_str = input("Enter the first number: ")
num2_str = input("Enter the second number: ")
# use float to input to convert it into a number
num1 = float(num1_str)
num2 = float(num2_str)

#print the inputted numbers from the user
print(f"Results for {num1} and {num2}:")


#perform arithmetic equations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2
modulus = num1 % num2
exponentiation = num1 ** num2
floor_division = num1 // num2

#displaying of results

print(f"Addition: {num1} + {num2} = {addition}")
print(f"Subtraction: {num1} + {num2} = {subtraction}")
print(f"Multiplication: {num1} * {num2} = {multiplication}")
print(f"Division: {num1} / {num2} = {division}")
print(f"Modulus: {num1} % {num2} = {modulus}")
print(f"Exponentiation: {num1} ** {num2} = {exponentiation}")
print(f"Floor Division: {num1} // {num2} = {floor_division}")

print() #print empty line

#String Operations
print("=== STRING OPERATIONS ===")
sample_name = "John Roberts"

# Concatenation
greeting = "Hello, " + sample_name + " from " + city + "!"
print(f"Concatenated greeting: {greeting}")

# Uppercase and Lowercase
print(f"Name in uppercase: {sample_name.upper()}")
print(f"Name in lowercase: {sample_name.lower()}")

name_length = len(sample_name)
print(f"Name length: {name_length} characters")
formatted_info = f"{sample_name} is {user_age} years old, {user_height}m tall, and lives in {city}."
print(f"Formatted user info: {formatted_info}")

print()

#Data Type Information
print("=== DATA TYPE INFORMATION ===")
print(f"Type of user_name: {type(user_name)}")
print(f"Type of user_age: {type(user_age)}")
print(f"Type of user_height: {type(user_height)}")
print(f"Type of is_student: {type(is_student)}")
print(f"Type of addition result: {type(addition)}")

print()
#Comparison Operations
print("=== COMPARISON OPERATIONS ===")
print(f"Is {num1} equal to {num2}? {num1 == num2}")
print(f"Is {num1} greater than {num2}? {num1 > num2}")
print(f"Is {num1} less than or equal to {num2}? {num1 <= num2}")

print()

print("=== ACTIVITY COMPLETE ===")