# cristina-ayres-python
 homework Lesson 1 - Python Basics 

# ==========================================
# Profile Card Builder
# ==========================================

# Section 1 - Variables

name = "Tina Lopes"
age = 45
city = "Charlotte"
occupation = "CEO"

# Section 2 - Print Information

print("Name:", name)
print("Age:", age)
print("City:", city)
print("Occupation:", occupation)

# Section 3 - Formatted Profile Card

print()
print("****************************")
print("      PROFILE CARD")
print("****************************")
print("Name:       ", name)
print("Age:        ", age)
print("City:       ", city)
print("Occupation: ", occupation)
print("****************************")

# Section 4 - String Formatting

print()
print(f"{name} is {age} years old.")
print(f"They live in {city}.")
print(f"They work as a {occupation}.")

# Section 5 - User Input

print()
print("Create Your Own Profile")

user_name = input("Enter your name: ")
user_age = input("Enter your age: ")
user_city = input("Enter your city: ")
user_job = input("Enter your occupation: ")

print()
print("****************************")
print("      PROFILE CARD")
print("****************************")
print(f"Name:       {user_name}")
print(f"Age:        {user_age}")
print(f"City:       {user_city}")
print(f"Occupation: {user_job}")
print("****************************")
