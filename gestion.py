from pathlib import Path
dict={"comptable":"COMTAPBILITE",
      "designeur":"DESIGN",
      "employer":"EMPLOYER",
      "developpeur":"DEVELOPPEMENT",
      "ingenieur reseaux":"RESEAUX",
      "directeur":"DIRIGEANT"}
valeur=int(input("Entrez le numero qui vous corespond:\n" \
"1. directeur\n" 
"2. ingenieur reseaux\n" 
"3. developpeur\n" 
"4. comptable\n" 
"5. employer\n" 
"6. designeur: "
 ))
nom=str(input("Entrez votre Nom complet: "))
tel=int(input("Entrez votre numero de telephone: "))
taille=float(input("Quel est votre taille: "))
age=int(input(" Quel votre age: "))
experience=int(input("Combien d'annee d'experience avez vous:"))
recidance=str(input("Ou viez vous:"))
chemin=Path("F:\\DOSSIER_ENT")
if valeur== 1:
    chemin=chemin / dict["directeur"]
    chemin.mkdir(exist_ok=True)
if valeur == 2:
       chemin=chemin / dict["ingenieur reseaux"]
       chemin.mkdir(exist_ok=True) 
if valeur == 3:
     chemin=chemin / dict["developpeur"]
     chemin.mkdir(exist_ok=True)
if valeur == 4:
     chemin=chemin / dict["comptable"]
     chemin.mkdir(exist_ok=True)    
if valeur == 5:
     chemin=chemin / dict["employer"]
     chemin.mkdir(exist_ok=True) 
if valeur == 6:
      chemin=chemin / dict["designeur"]
      chemin.mkdir(exist_ok=True)    
chemin=chemin /(f"{nom}.txt")
chemin.touch(exist_ok=True)
nouveau=(f"NOM: {nom}\nTEL: {tel}\nTAILLE:{taille} m\nAGE:{age} ans\nANNEE D'EXPERIENCE:{experience} ans\nRECIDE A:{recidance}")
ancien=chemin.read_text() 
if nouveau in ancien:
     print(f"{nom} est deja ajoute".upper())
else:
     chemin.write_text(ancien + nouveau)     
     print("Vous avez etes ajouter avec succes".upper())                