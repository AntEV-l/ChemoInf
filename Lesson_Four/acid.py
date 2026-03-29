from rdkit import Chem
from rdkit.Chem import Draw

smiles = "CC(O)C(=O)O"  # Молочная кислота БЕЗ указания стереохимии
mol = Chem.MolFromSmiles(smiles)

print("Анализируем молекулу:", smiles)
print("=" * 60)

# Находим ВСЕ потенциальные хиральные центры
chiral_centers = Chem.FindMolChiralCenters(mol, includeUnassigned=True)

print(f"RDKit нашёл {len(chiral_centers)} потенциальных хиральных центра(ов)\n")

for center in chiral_centers:
    atom_idx = center[0]  # Номер атома
    config = center[1]  # ?  или @  или @@

    atom = mol.GetAtomWithIdx(atom_idx)
    symbol = atom.GetSymbol()

    # Получаем список всех соседей этого атома (заместителей)
    neighbors = [n.GetSymbol() for n in atom.GetNeighbors()]

    print(f"Атом №{atom_idx} ({symbol})")
    print(f"   Соседи: {neighbors} + невидимый H")
    print(f"   Статус стереохимии: {config}")

    if config == '?':
        print("   → RDKit видит 4 разных заместителя, но стереохимия НЕ указана!")
        print("   → Это хиральный центр, но неизвестно, L или D форма.\n")
    else:
        print("   → Стереохимия явно указана (@ или @@)\n")

# Рисуем молекулу
img = Draw.MolToImage(mol, size=(500, 400), legend="Молочная кислота (без стерео)")
img.show()