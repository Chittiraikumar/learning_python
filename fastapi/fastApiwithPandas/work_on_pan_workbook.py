import pandas as pd
from pathlib import Path


sheet_name1 = {
    "emp_id": [101, 102,103],
    "name": ["Chittirai kumar N", "Raja Ram", "Suresh"],
    "department_id": [1, 2, 3],
    "age": [35, 38, 34],
    "address": ["Bangalore", "Thoothukudi", "Chennai"]    
}

sheet_name2 = {
    "department_id": [1, 2, 3],
    "department": ["QA", "Dev", "UI/UX"]
}

sheet_name3 = {
    "emp_id": [101, 102,103],
    "salary": [50000, 80000, 90000]
}

### Converting Dictnory value as pandas DataFrame [Rows, Column]

employees = pd.DataFrame(sheet_name1)
departments = pd.DataFrame(sheet_name2)
salary =pd.DataFrame(sheet_name3)

path = Path("./company.xlsx")

if path.exists():
    print(f"File Already Exist {path.name}")
else:
    with pd.ExcelWriter(path=path, engine="openpyxl") as writer:
        employees.to_excel(excel_writer=writer,sheet_name="Employees", index=False)
        departments.to_excel(excel_writer=writer, sheet_name="Departments", index=False)
        print("Excel workbook created successfully")


### Append Salary Sheet in existing Excel file

with pd.ExcelWriter(path=path, engine="openpyxl", mode="a", if_sheet_exists="error") as writer:
    if "Salary" in writer.sheets:
        print("Salary sheet Already Exist")
    else:
        salary.to_excel(writer, sheet_name="Salary", index=False)
        print("Salary sheet added successfully")


### Read the Data from Excel sheet

print(pd.ExcelFile(path_or_buffer=path).sheet_names) # read sheetnames from Excel book

df=pd.read_excel(io=path, sheet_name=["Employees","Departments","Salary"])

# print(f"{df["Employees"]} \n {df["Departments"]} \n {df["Salary"]}")

print(pd.read_excel(path, sheet_name=0, usecols=["name", "address"], ))

