# Section 1

name = "tina"
age = 25
height = 7
is_student = "true"

print (name, type(name))
print (age, type(age))
print (height, type(height))
print (is_student, type(is_student))
print ()

# Section 2
user_name = input ("What is your name?")

birth_year_input = input ("What year were you born?")

birth_year = int(birth_year_input)
current_year = 2026
approx_age = current_year - birth_year

print(f"Hi, {user_name}! You are approximately {approx_age} years old.")
print()

#Section 3
num1_input = input ("Enter the first number: ")
num2_input = input ("Enter the second number: ")
num1 = float(num1_input)
num2 = float(num2_input)
product = num1 * num2
print(f"{num1} x {num2} = {product}")
print()

#Section 4
item_name = "python_textbook"
price = 29.99
quantity = 2
total = price * quantity

print("===========================")
print("      RECEIPT")
print("===========================")
print(f"Item:     {item_name}")
print(f"Price:    ${price}")
print(f"Quantity:    {quantity}")
print(f"Total:    ${total:.2f}")
print("===========================")
print()

#Section 5
profile_name = input ("Enter your name: ")
hometown = input ("Enter your hometown: ")
hobby = input ("Enter your favorite hobby: ")
fun_fact = input ("Enter your favorite fun fact about yourself: ")
profile_birth_year = int(input("Enter the year you were born: "))
profile_age = current_year - profile_birth_year

print("=============================")
print(f"    PROFILE: {profile_name}")
print("=============================")
print(f"Hometown:   {hometown}")
print(f"Hobby:      {hobby}")
print(f"Fun Fact:   {fun_fact}")
print(f"Age:        {profile_age}")
print("=============================")


