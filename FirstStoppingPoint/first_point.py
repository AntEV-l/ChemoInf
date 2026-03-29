from rdkit import Chem
from rdkit.Chem import Descriptors, Draw

def audit_cosmetic_ingredient(smiles, name="Неизвестный актив"):
    """
    Проверяет косметический актив по ключевым параметрам.
    Выводит структурированный отчёт.
    """
    print(f"\n{'='*70}")
    print(f"Аудит актива: {name}")
    print(f"SMILES: {smiles}")
    print(f"{'-'*70}")

    try:
        mol = Chem.MolFromSmiles(smiles)
        if mol is None:
            print("❌ Ошибка: RDKit не распознал SMILES → строка некорректная")
            return

        # Основные дескрипторы
        mw   = Descriptors.MolWt(mol)
        logp = Descriptors.MolLogP(mol)
        tpsa = Descriptors.TPSA(mol)
        hbd  = Descriptors.NumHDonors(mol)
        hba  = Descriptors.NumHAcceptors(mol)

        # Вывод свойств
        print("Физико-химические свойства:")
        print(f"  • MW    : {mw:8.2f} Da")
        print(f"  • logP  : {logp:8.2f}")
        print(f"  • TPSA  : {tpsa:8.2f} Å²")
        print(f"  • HBD   : {hbd:8d}")
        print(f"  • HBA   : {hba:8d}")

        # Простая интерпретация для косметики (не строгие правила!)
        comments = []
        if mw > 700:
            comments.append("⚠️ MW очень большой → скорее поверхностное действие")
        elif mw < 100:
            comments.append("⚠️ MW маленький → может глубоко проникать (риск системного действия)")
        else:
            comments.append("✓ MW в типичном диапазоне косметических активов")

        if logp > 6:
            comments.append("⚠️ Высокий logP → маслянистость, плёнка, плохая смываемость")
        elif logp < -2:
            comments.append("⚠️ Низкий logP → очень гидрофильный, может плохо задерживаться на коже")
        else:
            comments.append("✓ logP в комфортной зоне")

        print("\nКомментарии по свойствам:")
        for c in comments:
            print(f"  {c}")

        # Стереохимия
        print("\nСтереохимия:")
        chiral_centers = Chem.FindMolChiralCenters(mol, includeUnassigned=True)

        if not chiral_centers:
            print("  → Ахиральная молекула (нет хиральных центров)")
        else:
            undefined = sum(1 for _, conf in chiral_centers if conf == '?')
            print(f"  → Найдено хиральных центров: {len(chiral_centers)}")
            if undefined > 0:
                print(f"  ⚠️  {undefined} неопределённых центра(ов) — нужна точная стереохимия!")
            else:
                print("  ✓ Стереохимия полностью указана")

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
                print("=========================")
                print(f"Атом {atom_idx} ({atom_symbol}) → конфигурация: {config} =>{ld}")

        # Финальная оценка (очень мягкая, косметическая)
        print("\nОбщая оценка для косметики:")
        if mw > 1000:
            print("❌ Слишком большая молекула — скорее всего неактивна")
        elif undefined > 0:
            print("⚠️ Есть неопределённая стереохимия — нужно уточнить изомер")
        elif logp > 7 or mw > 800:
            print("⚠️ Пограничный кандидат — скорее всего поверхностный эффект")
        else:
            print("✅ Хороший кандидат для косметической формулы")

        # Показываем молекулу
        print("\nМолекула:")
        img = Draw.MolToImage(mol, size=(500, 400), legend=name)
        img.show()

    except Exception as e:
        print(f"❌ Ошибка при обработке: {str(e)}")

# Пример использования (можно раскомментировать)
audit_cosmetic_ingredient("C[C@H](O)C(=O)O", "L-Молочная кислота")
audit_cosmetic_ingredient("CC(O)C(=O)O", "L-Молочная кислота")
# audit_cosmetic_ingredient("CC(O)C(=O)O", "DL-Молочная кислота")
# audit_cosmetic_ingredient("NC(=O)c1cccnc1", "Ниацинамид")