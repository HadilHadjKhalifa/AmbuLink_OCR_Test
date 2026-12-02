from PIL import Image, ImageDraw, ImageFont
import arabic_reshaper
from bidi.algorithm import get_display
largeur=1000
hauteur=600
image=Image.new("RGB",(largeur,hauteur),"white")
draw=ImageDraw.Draw(image)
font_fr=ImageFont.truetype("C:/Windows/Fonts/arial.ttf",35)
draw.text((50,40),"FICHE ENTREPRISE",fill="black",font=font_fr)
draw.text((50,150),"Nom : AmbuLink Services",fill="black",font=font_fr)
draw.text((50,230),"Matricule fiscal : 1234567/A/B/C/000",fill="black",font=font_fr)
draw.text((50,310),"Adresse : Avenue Habib Bourguiba,Sfax",fill="black",font=font_fr)
image.save("images/fiche_fr.png")
print("Fiche française créée avec succès !")
print("Fiche française créée avec succès !")
image_ar=Image.new("RGB",(largeur,hauteur),"white")
draw_ar=ImageDraw.Draw(image_ar)
font=ImageFont.truetype("C:/Windows/Fonts/arial.ttf",40)
def ecrire_arabe(position,texte):
    texte=arabic_reshaper.reshape(texte)
    texte=get_display(texte)
    draw_ar.text(position,texte,fill="black",font=font)
ecrire_arabe((500,50),"بطاقة تعريف المؤسسة")
ecrire_arabe((500,170),"اسم المؤسسة: خدمات أمبوليك")
ecrire_arabe((500,260),"المعرف الجبائي:")
draw_ar.text((500,310),"1234567/A/B/C/000",fill="black",font=font)
ecrire_arabe((50,350),"العنوان: شارع الحبيب بورقيبة، صفاقس")
image_ar.save("images/fiche_ar.png")
print("Fiche arabe créée avec succès !")
print("Les deux fiches ont été générées !")

