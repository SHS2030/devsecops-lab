"""CampusDevoirs : portail fictif de consultation des devoirs.

ATTENTION : cette version est volontairement vulnérable (TP DevSecOps).
"""

import hashlib
import os
import secrets

from flask import Flask, abort, redirect, render_template, session

from campus.donnees import DEVOIRS, ETUDIANTS

app = Flask(__name__)
app.secret_key = os.environ.get("CLE_SESSION") or secrets.token_hex(32)


def empreinte(texte):
    """Empreinte affichée sur l'accusé de dépôt."""
    return hashlib.md5(texte.encode()).hexdigest()


@app.errorhandler(403)
def acces_refuse(_erreur):
    return render_template("refuse.html"), 403


@app.get("/")
def accueil():
    return render_template("accueil.html", etudiants=ETUDIANTS)


@app.get("/connexion/<identifiant>")
def connexion(identifiant):
    # Connexion simplifiée pour le TP : pas de mot de passe.
    if identifiant not in ETUDIANTS:
        abort(404)
    session["utilisateur"] = identifiant
    numero = next(n for n, d in DEVOIRS.items() if d["proprietaire"] == identifiant)
    return redirect(f"/devoirs/{numero}")


@app.get("/devoirs/<int:numero>")
def lire_devoir(numero):
    utilisateur = session.get("utilisateur")
    if utilisateur is None:
        abort(401)

    devoir = DEVOIRS.get(numero)
    if devoir is None:
        abort(404)

    return render_template(
        "devoir.html",
        numero=numero,
        devoir=devoir,
        lecteur=ETUDIANTS[utilisateur],
        auteur=ETUDIANTS[devoir["proprietaire"]],
        empreinte=empreinte(devoir["contenu"]),
    )


if __name__ == "__main__":
    app.run(port=8080)
