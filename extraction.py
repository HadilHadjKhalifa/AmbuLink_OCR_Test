import re
import json
def extraire_informations(texte):
    texte = texte.replace("\u200e","")
    texte = texte.replace("\u200f","")
    texte = texte.replace("»","،")
    informations={"nom_entreprise":None,"matricule_fiscal":None,"adresse":None}
    nom=re.search(r"(?:Nom|اسم المؤسسة)\s*[:：]\s*(.+)",texte,re.IGNORECASE)
    if nom:
        informations["nom_entreprise"]=nom.group(1).strip()
    matricule=re.search(r"(?:Matricule fiscal|المعرف الجبائي)\s*[:：]?\s*([A-Z0-9/]+)",texte,re.IGNORECASE)
    if matricule:
        informations["matricule_fiscal"]=matricule.group(1).strip()
    adresse=re.search(r"(?:Adresse|العنوان)\s*[:：]\s*(.+)",texte,re.IGNORECASE)
    if adresse:
        informations["adresse"]=adresse.group(1).strip()
    return informations
def enregistrer_json(informations,nom_fichier):
    with open(nom_fichier,"w",encoding="utf-8") as fichier:
        json.dump(informations,fichier,ensure_ascii=False,indent=4)
    print(f"Fichier JSON créé:{nom_fichier}")