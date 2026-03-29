from rdkit import Chem
from create_smiles import create_molecule, create_smiles_list
from rdkit.Chem import Draw, Descriptors


def create_image(mol:Chem.Mol):
    try:
        image = Draw.MolToImage(mol)
        image.show()
        return image
    except ValueError:
        return ValueError("Invalid SMILES")