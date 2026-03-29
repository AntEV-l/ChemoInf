from rdkit import Chem

def create_molecule(smiles:str):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return ValueError ("Invalid SMILES")
    return Chem.MolFromSmiles(smiles)

def create_smiles_list(smiles:list[str]):
    smiles_list = []
    for smi in smiles:
        if isinstance(smi, str):
            mol = Chem.MolFromSmiles(smi)
            if mol is None:
                return ValueError ("Invalid SMILES")
        smiles_list.append(smi)
    return smiles_list