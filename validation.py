import re
def nettoyer_texte(texte):
    texte=texte.replace("»","،")
    texte=texte.replace("\u200e","")
    texte=texte.replace("\u200f","")
    lignes=texte.splitlines()
    lignes_propres= []
    for ligne in lignes:
        ligne=ligne.strip()
        if ligne !="":
            lignes_propres.append(ligne)
    texte_propre="\n".join(lignes_propres)
    return texte_propre
def verifier_matricule(matricule):
    pattern=r"^\d{7}/[A-Z]/[A-Z]/[A-Z]/\d{3}$"
    if re.match(pattern,matricule):
        return True
    else:
        return False
