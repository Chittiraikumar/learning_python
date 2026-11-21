from datetime import date
print("        1. Data types in python")

name = "Chittirai Kumar N"
roleNumber = 17
birthday = date(1991, 4, 17)
married = True
qaExperianceInYears = 9.6

print("=" * 40)
print("        PERSONAL INFORMATION")
print("=" * 40)

print(
    f"My Name is: {name.title()}\n"
    f"My Birthday is: {birthday.strftime("%d-%B-%Y")}\n"
    f"My Role Number is: {roleNumber}\n"
    f"Married: {'Yes' if married else 'No'}\n"
    f"QA Experience: {qaExperianceInYears} years"
)
print("=" * 40)


print("=" * 40)
print("        2. How to know the Types of Data")
print("=" * 40)

print(
    f"My Name input is: {type(name.title())}\n"
    f"My Birthday input is: {type(birthday.strftime("%d-%B-%Y"))}\n"
    f"My Role Number input  is: {type(roleNumber)}\n"
    f"Married input is: {type(married)}\n"
    f"QA Experience input is: {type(qaExperianceInYears)} years"
)
print("=" * 40)
