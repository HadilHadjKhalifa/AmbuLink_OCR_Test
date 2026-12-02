import pytesseract
from PIL import Image
import extraction
import validation
import arabic_reshaper
from bidi.algorithm import get_display
pytesseract.pytesseract.tesseract_cmd=r"C:\Program Files\Tesseract-OCR\tesseract.exe"
image_fr=Image.open("images/fiche_fr.png")
texte_fr=pytesseract.image_to_string(image_fr,lang="fra")
print("Texte extrait de la fiche française :")
print(texte_fr)
texte_fr=validation.nettoyer_texte(texte_fr)
informations_fr=extraction.extraire_informations(texte_fr)
matricule_fr=informations_fr["matricule_fiscal"]
if matricule_fr:
    if validation.verifier_matricule(matricule_fr):
        print("Matricule fiscal français valide")
    else:
        print("Matricule fiscal français invalide")
print("\nInformations de la fiche française :")
print(informations_fr)
extraction.enregistrer_json(informations_fr,"outputs/resultat_fr.json")
image_ar=Image.open("images/fiche_ar.png")
texte_ar=pytesseract.image_to_string(image_ar,lang="ara+eng")
print("\nTexte extrait de la fiche arabe :")
print(texte_ar)
texte_ar=validation.nettoyer_texte(texte_ar)
informations_ar=extraction.extraire_informations(texte_ar)
matricule_ar=informations_ar["matricule_fiscal"]
if matricule_ar:
    if validation.verifier_matricule(matricule_ar):
        print("Matricule fiscal arabe valide")
    else:
        print("Matricule fiscal arabe invalide")
print("\nInformations de la fiche arabe :")
print(informations_ar)
extraction.enregistrer_json(informations_ar,"outputs/resultat_ar.json")
texte_ar_affichage=arabic_reshaper.reshape(texte_ar)
texte_ar_affichage=get_display(texte_ar_affichage)
print("\nTexte arabe correctement affiché :")
print(texte_ar_affichage)

