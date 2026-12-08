# Import Flask SLIDE 98
#IMPORT DU RENDER TEMPLATE SLIDE 111
from flask import Flask, render_template, request, redirect, url_for
import json
# INSTALLER application slide 99
app = Flask(__name__)


#MAINTENANT ICI CODE PYHTON DE LA LOGIQUE DU SERVEUR

#slide 138
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15},
]

# SLIDE 101 102 103 JUSQUA 109 EXPLICATION DES ROUTES
@app.route("/")
def index():
    lignes = len(persons)
    points = sum(p["points"] for p in persons)
   #FONCTION RENDER TEMLATE POUR RETURN UN DOC HTML SLIDE 113
    return render_template("index.html", persons=persons, lignes=lignes, points=points)

# Route qui affiche le formulaire d'ajout 
@app.route("/formAdd")
def formAdd():
    return render_template("formAdd.html")

#  mEthode POST 132
@app.route("/addPerson", methods=["POST"])
def addPerson():
    # Récupération des champs grâce à leur attribut name 
    nom = request.form["nom"].strip()
    prenom = request.form["prenom"].strip()
    points = request.form["points"]

    # Condition : champs remplis et points entiers positifs 
    if nom and prenom and points.isdecimal():
        
        persons.append({"nom": nom, "prenom": prenom, "points": int(points)})

    
    return redirect(url_for("index"))
# Route qui affiche le formulaire de suppression 
@app.route("/formDelete")
def formDelete():
    return render_template("formDelete.html")

# Route qui traite la suppression
@app.route("/deletePerson", methods=["POST"])
def deletePerson():
    # RécupérER name="id" 
    id = request.form["id"]

    
    if id.isdecimal() and 1 <= int(id) <= len(persons):
        persons.pop(int(id) - 1)

    # Retour à la page d'accueil 
    return redirect(url_for("index"))

# Route qui affiche les données au format JSON 
@app.route("/dataJson")
def dataJson():
    resultat = {
        "data": persons,
        "lignes": len(persons),
        "points": sum(p["points"] for p in persons),
    }
    # Encodage en JSON, en gardant les accents 
    texte = json.dumps(resultat, ensure_ascii=False)
    # Affichage dans la console du serveur 
    print(texte)
    return render_template("dataJson.html", texte=texte, resultat=resultat)


# SLIDE 99
if __name__ == "__main__":
    app.run(debug=True)