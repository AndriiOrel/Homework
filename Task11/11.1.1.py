def process_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    if age % 2 == 0:
        print(f"Your age ({age}) is even.")
    else:
        print(f"Your age ({age}) is odd.")

try:
    user_age = int(input("Enter your age: "))
    process_age(user_age)
except ValueError as e:
    print("Error:", e)
