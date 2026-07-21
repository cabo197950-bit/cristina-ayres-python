# Section 1

# Section 1 - Variables and Types

name = "Tina Lopes"      # string
age = 45                 # integer
height = 5.4             # float
is_student = True        # boolean

print(name, type(name))
print(age, type(age))
print(height, type(height))
print(is_student, type(is_student))

# Section 2
user_name = input ("What is your name?")

birth_year_input = input ("What year were you born?")

birth_year = int(birth_year_input)
current_year = 2026
approx_age = current_year - birth_year

print(f"Hi, {user_name}! You are approximately {approx_age} years old.")
print()

#Section 3
number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))

product = number1 * number2

print(f"{number1} × {number2} = {product}")

#Section 4
item = "Python textbook"
price = 29.99
quantity = 2
total = price * quantity

print("===========================")
print("         RECEIPT")
print("===========================")
print(f"Item:      {item}")
print(f"Price:     ${price:.2f}")
print(f"Quantity:  {quantity}")
print("---------------------------")
print(f"Total:     ${total:.2f}")
print("===========================")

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


