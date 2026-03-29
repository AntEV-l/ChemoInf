from rdkit import Chem
from rdkit.Chem import Draw, AllChem


# Примеры косметических активов с разной стереохимией
cosmetic_examples = [
    ("L-Молочная кислота (правильная стереохимия)", "C[C@H](O)C(=O)O"),
    ("Молочная кислота без стерео (проблема!)", "CC(O)C(=O)O"),
    ("L-Аскорбиновая кислота (Витамин C)", "OC[C@H]1OC(=O)[C@H](O)[C@@H]1O"),
    ("Ниацинамид (без хиральных центров)", "NC(=O)c1cccnc1"),
    ("L-Аргинин (аминокислота)", "N[C@@H](CCCN=C(N)N)C(=O)O"),
    ("D-Глюкоза (правильная)", "OC[C@H]1OC(O)[C@H](O)[C@@H](O)[C@@H]1O"),
    ("Ретинол (без стерео в этом SMILES)", "CC1=C(C=CC(C)=CC=CC(C)=CCO)C(C)(C)CCC1"),
]

print("=проверка стехериометрии=")

for index,(element, smile)  in enumerate(cosmetic_examples):
    print(f"{index + 1:2d}. {element}")
    print(f"   SMILES: {smile}")

    mol = Chem.MolFromSmiles(smile)
    if mol is None:
        print("   ❌ RDKit не смог распарсить SMILES\n")
        continue
    # check chirality
    # FindMolChiralCenters ищет все хиральные центры в молекуле
    # includeUnassigned=True — очень важно! Показывает даже те центры, где стереохимия не указана (знак ?)
    chiral_centers = Chem.FindMolChiralCenters(mol, includeUnassigned=True)
    if not chiral_centers:
        print("chiral centers not found")
    else:
        # Считаем, сколько центров имеют неопределённую стереохимию (знак '?')
        #генераторное выражение (generator expression).
        count = sum (1 for center in chiral_centers if center[1] == "?")

        print(f"{count} chiral centers found: {len(chiral_centers)}")
        # Если есть хотя бы один неопределённый центр — выдаём предупреждение
        if count > 0:
            print(f"   ⚠️  НЕОПРЕДЕЛЁННЫХ центров: {count}  ← ПРОБЛЕМА!")
            print("   Рекомендация: нужно указать @ или @@ в SMILES")
        else:
            print("   ✅ Все хиральные центры имеют указанную стереохимию")

            # Выводим подробную информацию по каждому хиральному центру
        for center in chiral_centers:
            atom_idx = center[0]  # Номер атома в молекуле
            config = center[1]  # Конфигурация: '@', '@@' или '?'
            atom_symbol = mol.GetAtomWithIdx(atom_idx).GetSymbol()  # Какой это атом (C, O, N...)
            if config == '?':
                ld = "НЕИЗВЕСТНО (нужно указать @ или @@)"
            elif config == 'S':
                ld = "L-изомер (желательный в косметике)"
            elif config == 'R':
                ld = "D-изомер"
            else:
                ld = config
            print(f"      Атом {atom_idx} ({atom_symbol}) → конфигурация: {config} =>{ld}")

    print("-" * 70)