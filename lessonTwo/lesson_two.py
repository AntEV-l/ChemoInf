from rdkit import Chem
from rdkit.Chem import Draw, Descriptors

smiles = "CC(=O)OC1=CC=CC=C1C(=O)O"

molecule = Chem.MolFromSmiles(smiles)

try:
    molecule_weight = Descriptors.ExactMolWt(molecule)

    #TPSA — чем меньше, тем легче молекула проходит через клеточную мембрану
    TPSA_MOLECULE  = Descriptors.TPSA(molecule)
    labute_asa = Descriptors.LabuteASA(molecule)
    print(f"TPSA (полярная поверхность): { TPSA_MOLECULE:.1f} Å² labete_asa = {labute_asa:.1f}")
    h_donors = Descriptors.NumHDonors(molecule)
    print(molecule_weight, TPSA_MOLECULE, h_donors)
except ValueError:
    print("ValueError")