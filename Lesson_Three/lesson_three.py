from rdkit import Chem
from rdkit.Chem import Descriptors, Draw

cosmetic_list = [
    "CC(=O)NC1=CC=C(O)C=C1",                     # 0 — парацетамол (иногда используют как аналог антиоксиданта/осветлителя)
    "OC1=CC(O)=CC(O)=C1",                         # 1 — флороглюцинол (антиоксидант, стабилизатор)
    "C1=CC=C(C=C1)C(=O)C2=C(C=C(C=C2)O)O",       # 2 — оксибензон (Benzophenone-3, химический UV-фильтр)
    "CCCCCCOC(=O)C1=CC=C(C=C1)O",                 # 3 — этилгексил салицилат (Octyl Salicylate, UV-фильтр)
    "CC(C)CCCCCOC(=O)C1=C(C=CC(=C1)O)O",         # 4 — гомосалат (Homosalate, UV-фильтр)
    "COC1=CC(=CC(=C1OC)OC)C(=O)C2=C(C=CC(=C2)O)O", # 5 — авобензон (Butyl Methoxydibenzoylmethane, авобензон)
    "CC1=C(C(CCC1)(C)C)C=CC(=CC=CC(=CCO)C)C",
    "CCCCCCCCCCCCCCCC[N+](C)(C)C.[Cl-]" # Цетримония хлорид
]
smile = cosmetic_list[7]
molecule = Chem.MolFromSmiles(smile)
try:
    mw = Descriptors.MolWt(molecule)
    logP = Descriptors.MolLogP(molecule)
    h_donors = Descriptors.NumHDonors(molecule)
    h_acceptors = Descriptors.NumHAcceptors(molecule)
    tpsa = Descriptors.TPSA(molecule)
    #получения заряда
    active_part = smile.split(".")[0]
    hair_mol = Chem.MolFromSmiles(active_part)
    Z_for_hair = Chem.GetFormalCharge(hair_mol)
    print(smile)
    print(f"Molecule Weight: {mw} Da, logP:{logP}, h_donors:{h_donors}, h_acceptors:{h_acceptors}, tpsa:{tpsa}, Z_for_hair:{Z_for_hair}")
    if mw > 600:
        print("⚠️ MW большой → скорее всего поверхностное действие (хорошо для барьерных/UV-фильтров)")
    elif mw < 100:
        print("⚠️ MW очень маленький → может глубоко проникать (риск раздражения или системного всасывания)")
    else:
        print("✅ MW в комфортной зоне для большинства активов")

    if logP > 6:
        print("⚠️ Высокий logP → склонность к плёнке, маслянистости, плохой смываемости")
    elif logP < -1:
        print("⚠️ Низкий logP → гидрофильный, может плохо удерживаться на коже")
    else:
        print("✅ LogP в типичном диапазоне для косметики")
except ValueError:
    print(ValueError)