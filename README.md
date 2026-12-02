# AmbuLink OCR Test
## Présentation du projet
Ce projet consiste à développer un système OCR permettant d'extraire automatiquement des informations à partir de deux fiches d'entreprise fictives,l'une en français et l'autre en arabe.
Les informations extraites sont :
-Nom de l'entreprise
-Matricule fiscal
-Adresse
Les résultats sont enregistrés au format JSON.
## Technologies utilisées
-Python
-Tesseract OCR
-Pytesseract
-Pillow
-Arabic Reshaper
-Python-Bidi
## Structure du projet
AmbuLink_OCR_Test/
├── images/
├── outputs/
├── extraction.py
├── generate_cards.py
├── main.py
├── validation.py
├── requirements.txt
└── README.md
## Installation et exécution
Installer les dépendances :
pip install -r requirements.txt
Installer également Tesseract OCR sur la machine.
Exécuter le programme :
python main.py
## Résultats
Les informations extraites sont enregistrées dans :
 'outputs/resultat_fr.json'
 'outputs/resultat_ar.json'
##Précision et difficultés rencontrées
Les trois informations demandées ont été correctement extraites des deux fiches testées.
Les principales difficultés concernaient la reconnaissance du texte arabe, notamment le sens d'écriture de droite à gauche et certaines erreurs de reconnaissance des caractères et de la ponctuation.Ces difficultés ont été traitées grâce au nettoyage du texte et à l'utilisation de bibliothèques adaptées à la gestion de l'arabe.