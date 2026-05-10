# Name - Aparajita Guha
#Project Description - This is my first python project! It's a program that stores and displays personal information
# Welcome message

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("Welcome to Personal Info Manager")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")
#Step1: Store Statistic Information
name = "Aparajita"
age = 20
city ="Jamshedpur"
hobby ="reading"

#Display static information

print("~~~~~~Stored Personal Information~~~~~~")
print(f"Name   : {name}")
print(f"Age    : {age}")
print(f"City   : {city}")
print(f"Hobby  : {hobby}")

# Calculate age in months
age_in_months = age * 12
print(f"Age in Months : {age_in_months}")

print("\n*******************************************")

# Step 2: Get user input
favorite_food = input("Enter your favorite food: ")
favorite_color = input("Enter your favorite color: ")

# Basic input validation
if favorite_food == "":
    favorite_food = "Not Provided"

if favorite_color == "":
    favorite_color = "Not Provided"

# Step 3: Display all information
print("\n~~~~~~~~ PERSONAL DETAILS ~~~~~~~~")

print(f"Name            : {name}")
print(f"Age             : {age}")
print(f"City            : {city}")
print(f"Hobby           : {hobby}")
print(f"Favorite Food   : {favorite_food}")
print(f"Favorite Color  : {favorite_color}")

print("********************************************")

# Goodbye message
print("\nThank you for using Personal Info Manager!")
print("Have a great day 😊")