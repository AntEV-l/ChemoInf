from rdkit import Chem
import pandas as pd
import warnings

# === Самый надёжный способ отключения всех предупреждений RDKit в 2025-2026 ===
# Отключаем вывод логов RDKit
Chem.rdBase.DisableLog('rdApp.warning')
Chem.rdBase.DisableLog('rdApp.error')
Chem.rdBase.DisableLog('rdApp.info')

# Отключаем предупреждения Python
warnings.filterwarnings("ignore")
warnings.simplefilter("ignore")

print("=== Шаг 6: Канонизация SMILES, InChI и надёжная идентификация молекул ===\n")
print("Все предупреждения RDKit отключены успешно.\n")
# ==================== ТЕСТ НА ПРИМЕРАХ ====================
examples = [
    ("Ниацинамид", "NC(=O)c1cccnc1"),
    ("L-Молочная кислота", "C[C@H](O)C(=O)O"),
    ("DL-Молочная кислота", "CC(O)C(=O)O"),
    ("Аскорбиновая кислота", "OC[C@H]1OC(=O)[C@H](O)[C@@H]1O"),
    ("Ретинол", "CC1=C(C(CCC1)(C)C)C=CC(=CC=CC(=CCO)C)C"),
]

print("Сравнение разных представлений молекул:\n")

for name, smiles in examples:
    print(f"Название: {name}")
    print(f"Исходный SMILES     : {smiles}")

    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        print("   ❌ Не удалось распарсить\n")
        continue

    # Канонический SMILES (без стереохимии)
    canon = Chem.MolToSmiles(mol, canonical=True, isomericSmiles=False)

    # Изомерный SMILES (с сохранением стереохимии)
    iso = Chem.MolToSmiles(mol, canonical=True, isomericSmiles=True)

    # InChI и InChIKey
    inchi = Chem.MolToInchi(mol)
    inchi_key = Chem.MolToInchiKey(mol)

    print(f"Канонический SMILES : {canon}")
    print(f"Изомерный SMILES    : {iso}")
    print(f"InChI               : {inchi}")
    print(f"InChIKey            : {inchi_key}")

    # Проверка на неопределённую стереохимию
    chiral = Chem.FindMolChiralCenters(mol, includeUnassigned=True)
    undefined = sum(1 for _, c in chiral if c == '?')
    if undefined > 0:
        print(f"⚠️  Найдено неопределённых хиральных центров: {undefined}")

    print("-" * 90)

# ==================== ПРИМЕНЕНИЕ К НАШЕМУ СПИСКУ ====================
print("\nПрименяем канонизацию к файлу ingredients.csv...\n")

df = pd.read_csv("../lesson_Five/ingredients.csv")

df["canonical_smiles"] = None
df["isomeric_smiles"] = None
df["inchi"] = None
df["inchi_key"] = None
df["undefined_chiral"] = 0

for idx, row in df.iterrows():
    smiles = row["SMILES"]
    mol = Chem.MolFromSmiles(smiles)

    if mol is None:
        print(f"Ошибка: {row['INCI']} — некорректный SMILES")
        continue

    df.at[idx, "canonical_smiles"] = Chem.MolToSmiles(mol, canonical=True, isomericSmiles=False)
    df.at[idx, "isomeric_smiles"] = Chem.MolToSmiles(mol, canonical=True, isomericSmiles=True)
    df.at[idx, "inchi"] = Chem.MolToInchi(mol)
    df.at[idx, "inchi_key"] = Chem.MolToInchiKey(mol)

    # Считаем неопределённые хиральные центры
    chiral = Chem.FindMolChiralCenters(mol, includeUnassigned=True)
    df.at[idx, "undefined_chiral"] = sum(1 for _, c in chiral if c == '?')

print("Результат канонизации:")
print(df[["INCI", "canonical_smiles", "inchi_key", "undefined_chiral"]])

# Сохраняем
df.to_csv("ingredients_canonical.csv", index=False)
print("\nФайл сохранён: ingredients_canonical.csv")