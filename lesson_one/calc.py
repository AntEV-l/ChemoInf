from rdkit import Chem
from rdkit.Chem import  Descriptors, Draw , rdMolDescriptors

smile = "NC(=O)c1cccnc1"

mol = Chem.MolFromSmiles(smile)
img = Draw.MolToImage(mol, size=(800, 600))
logP = Descriptors.MolLogP(mol)
labute_asa = Descriptors.LabuteASA(mol)


print(logP, labute_asa)