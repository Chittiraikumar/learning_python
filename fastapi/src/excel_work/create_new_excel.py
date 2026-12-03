import pandas as pd
from pathlib import Path


parent_path = Path(__file__).parent.parent
excel_folder = parent_path / "Excel"
excel_folder.mkdir(exist_ok=True)

path = excel_folder / "MyData.xlsx"

if path.exists():
    print(f"Excel file already exists")
else:
    print(f"Excel file Not Present, Continue to create a File")

with pd.ExcelWriter(path=path, engine="openpyxl") as writer:
    pd.DataFrame().to_excel(writer, sheet_name="Employee", index=False)
    print("Empty Excel file Created Successfully")
