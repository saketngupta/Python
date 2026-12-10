import logging

logging.basicConfig(
    filename="error.log",
    level=logging.ERROR,
    format="%(levelname)s: %(message)s"
)

try:
    age = int(input("Enter your age: "))
    if age < 0 or age > 120:
        raise ValueError("Age must be between 0 and 120")
    print("Valid age:", age)
except ValueError as e:
    print("Invalid input!")
    logging.error(e)
finally:
    print("Program completed.")