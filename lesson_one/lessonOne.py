from rdkit import Chem
from rdkit.Chem import Draw, Descriptors
from create_smiles import create_molecule, create_smiles_list
from create_molecule import create_image

smiles = "CN1C=NC2=C1C(=O)N(C(=O)N2C)C"
test_smiles = ["C", "CCO", "O=C=O", "c1ccccc1"]

molecule = Chem.MolFromSmiles(smiles)
dna_smiles= Chem.MolFromFASTA("ATGC", flavor=9)
image = Draw.MolToImage(dna_smiles, size=(500, 500))
image.show()
try:
    molecule = create_molecule(smiles)
    create_image(molecule)
except ValueError:
    print(ValueError)

try:
    molecules = []
    names = []
    for smi in test_smiles:
        molecules.append(create_molecule(smi))
    if molecules:
        img = Draw.MolsToGridImage(molecules, molsPerRow=4, legends = [Chem.MolToSmiles(m) for m in molecules])
        img.show()
except ValueError:
    print(ValueError)