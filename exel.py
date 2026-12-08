import os
import pandas as pd

def save_to_excel(data, filename="data-umum.xlsx"):
    if not data:
        return

    df = pd.DataFrame(data)
    sheet_name = "Sheet1"

    if os.path.exists(filename):
        with pd.ExcelWriter(
            filename, engine="openpyxl", mode="a", if_sheet_exists="overlay"
        ) as writer:
            if sheet_name in writer.sheets:
                startrow = writer.sheets[sheet_name].max_row
                df.to_excel(writer, sheet_name=sheet_name, index=False, header=False, startrow=startrow)
            else:
                df.to_excel(writer, sheet_name=sheet_name, index=False)
    else:
        df.to_excel(filename, sheet_name=sheet_name, index=False)

    print(f" \033[32m[OK]\033[0m {len(data)} data berhasil disimpan ke {filename}\n")