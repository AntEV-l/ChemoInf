import pandas as pd
from rdkit import Chem
from rdkit.Chem import Descriptors
from openpyxl.styles import PatternFill, Font
from openpyxl.utils import get_column_letter


# ====================== ФУНКЦИЯ АУДИТА ======================
def quick_audit(smiles):
    result = {
        "status": "FAIL",
        "MW": None,
        "logP": None,
        "TPSA": None,
        "HBD": None,
        "HBA": None,
        "undefined_chiral": 0,
        "comment": ""
    }

    try:
        mol = Chem.MolFromSmiles(smiles.strip())
        if mol is None:
            result["comment"] = "Некорректный SMILES"
            return result

        result["MW"] = round(Descriptors.MolWt(mol), 2)
        result["logP"] = round(Descriptors.MolLogP(mol), 2)
        result["TPSA"] = round(Descriptors.TPSA(mol), 2)
        result["HBD"] = Descriptors.NumHDonors(mol)
        result["HBA"] = Descriptors.NumHAcceptors(mol)

        chiral = Chem.FindMolChiralCenters(mol, includeUnassigned=True)
        undefined = sum(1 for _, conf in chiral if conf == '?')
        result["undefined_chiral"] = undefined

        comments = []
        if undefined > 0:
            comments.append(f"Неуказанная стереохимия ({undefined} центр(ов))")
        if result["MW"] > 800:
            comments.append("Большая молекула (>800 Da)")
        if result["logP"] > 7:
            comments.append("Слишком липофильная")
        if result["MW"] < 80:
            comments.append("Очень маленькая молекула")

        if comments:
            result["status"] = "WARNING"
            result["comment"] = "; ".join(comments)
        else:
            result["status"] = "OK"

    except Exception as e:
        result["status"] = "ERROR"
        result["comment"] = f"Ошибка: {str(e)}"

    return result


# ====================== МАССОВЫЙ АУДИТ ======================
input_file = "ingredients.csv"
output_file = "audit_results.xlsx"

print(f"Читаем файл: {input_file}")
df = pd.read_csv(input_file)

print(f"Найдено строк: {len(df)}")

#create colums with None value
new_columns = ["status", "MW", "logP", "TPSA", "HBD", "HBA", "undefined_chiral", "comment"]
for col in new_columns:
    df[col] = None

print("\nОбрабатываем молекулы...\n")

for idx, row in df.iterrows():
    inci = row["INCI"]
    smiles = row["SMILES"]

    print(f"{idx + 1:2d}. {inci:<35} ... ", end="")

    audit = quick_audit(smiles)

    for col in new_columns:
        df.at[idx, col] = audit[col]

    print(audit["status"])

# ====================== СОХРАНЕНИЕ В EXCEL С ЦВЕТОВОЙ ПОДСВЕТКОЙ ======================
print("\nСохраняем в Excel с цветовой подсветкой...")

with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
    df.to_excel(writer, sheet_name='Аудит', index=False)

    ws = writer.sheets['Аудит']

    # Цвета
    green_fill = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
    yellow_fill = PatternFill(start_color='FFEB9C', end_color='FFEB9C', fill_type='solid')
    red_fill = PatternFill(start_color='FFC7CE', end_color='FFC7CE', fill_type='solid')
    bold_font = Font(bold=True)

    # Находим номер колонки "status"
    status_col_idx = df.columns.get_loc("status") + 1  # Excel начинается с 1

    # Подсвечиваем строки по статусу
    for row in range(2, len(df) + 2):  # начинаем со 2 строки (после заголовка)
        status = ws.cell(row=row, column=status_col_idx).value

        fill = None
        if status == "OK":
            fill = green_fill
        elif status == "WARNING":
            fill = yellow_fill
        elif status in ["FAIL", "ERROR"]:
            fill = red_fill

        if fill:
            # Подсвечиваем всю строку
            for col in range(1, len(df.columns) + 1):
                ws.cell(row=row, column=col).fill = fill

    # Делаем заголовок жирным
    for cell in ws[1]:
        cell.font = bold_font

    # Автоподбор ширины колонок
    for column in ws.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 3, 50)
        ws.column_dimensions[column_letter].width = adjusted_width

# ====================== ЛИСТ СО СВОДКОЙ ======================
summary = pd.DataFrame({
    'Метрика': ['Всего молекул', 'OK', 'WARNING', 'FAIL/ERROR'],
    'Количество': [
        len(df),
        len(df[df['status'] == 'OK']),
        len(df[df['status'] == 'WARNING']),
        len(df[df['status'].isin(['FAIL', 'ERROR'])])
    ]
})

with pd.ExcelWriter(output_file, engine='openpyxl', mode='a', if_sheet_exists='new') as writer:
    summary.to_excel(writer, sheet_name='Сводка', index=False)

print(f"\nГотово")