import pandas as pd

data = {
    "emp_id": [101, 102, 103, 104],
    "name": ["Arun", "Raja", "Suresh", "Kumar"],
    "department": ["QA", "Dev", "Testing", "UI/UX"],
    "salary": [50000, 60000, 70000, 80000]
}

df = pd.DataFrame(data)

# # Get complete row
# print(df.loc[0])

# # Get specific column value
# print(df.loc[0, "name"])

# # Get multiple columns
# print(df.loc[0, ["name", "salary"]])

# # Get multiple rows
# print(df.loc[0:2])

# # Get specific rows and columns
# print(df.loc[0:2, ["name", "salary"]])


# # Get first row
# print(df.iloc[0])

# # Get first row, second column
# print(df.iloc[0, 1])

# # Get first two rows
# print(df.iloc[0:2])

# # Get first two rows and first three columns
# print(df.iloc[0:2, 0:3])

# df.loc[df["emp_id"] == 101, ["salary"]] = 80555


# print(df)

# result = df.loc[df["emp_id"] == 101]

# print(result)



# Add new column insert()

salCol = df.columns.get_loc("salary")
df.insert(salCol+1, "experiance", [2,5,8,10])

print(df)