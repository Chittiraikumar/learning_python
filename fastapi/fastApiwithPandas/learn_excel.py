import pandas as pd

re = pd.read_excel(io="./user.xlsx")

print("*" *40)
print("     Read operation using Pandas")
print("*" *40)

print(" ### Filter records")
print(f"Filter the salay: above 50k \n{re[(re["salary"] > 50000)]}")
print("*" *40)

print(" ### Multiple conditions")
fil1 = re[(re["department"] == "QA") | (re["department"] == "Testing")]
print(f"Filtered with Department equal to QA or Testing:\n{fil1[['name', 'salary']]}")
print("*" *40)
fil2 = re[(re["department"] != "QA") & (re["department"] != "Testing")]
print(f"Filtered with Department not equal to QA or Testing:\n{fil2[['name', 'salary']]}")
print("*" *40)

print(" ### Sort records")


print("*" *40)
print("     Write operation using Pandas")
print("*" *40)

