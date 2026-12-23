# Laboratoire DevSecOps

Master 1 RSS, SUPDECO Dakar · Professeur : Souleymane H. Maizaboura

Application de TP **CampusDevoirs**, volontairement vulnérable : une vitrine statique (`site/`), publiée au TP 2, et un portail Python (`campus/`), qui ira plus tard sur Google Cloud. Ce sont des données d'exemple : n'y mettez aucune information personnelle.

## TP 1 · Créer votre laboratoire et attaquer

Rien à télécharger, rien à installer : tout se fait dans le navigateur.

### A. Créer votre dépôt

1. Connectez-vous à GitHub, ou créez un compte gratuit avec **Sign up**.
2. En haut à droite de cette page, cliquez sur le bouton vert **Use this template**, puis sur **Create a new repository**. *Le bouton n'apparaît que si vous êtes connecté.*
3. **Repository name** : `devsecops-lab-prenom-nom`, avec votre prénom et votre nom, sans accent ni espace. Exemple : `devsecops-lab-awa-ndiaye`.
4. Choisissez **Public**, puis cliquez sur **Create repository**.

### B. Ouvrir votre espace de travail

5. Dans **votre** dépôt (votre nom est en haut à gauche), cliquez sur le bouton vert **Code**, puis sur l'onglet **Codespaces**, puis sur **Create codespace on main**.
6. Attendez une à deux minutes : VS Code s'ouvre dans votre navigateur.

### C. Lancer l'application

7. Dans le terminal, en bas de l'écran, tapez ces deux commandes, l'une après l'autre :

```bash
pip install -r requirements-dev.txt
python -m campus.app
```

8. Cliquez sur **Open in Browser** quand le port 8080 est proposé. Sinon : onglet **PORTS**, puis l'icône du globe.

### D. Attaquer

9. Cliquez sur **Awa Ndiaye**. L'adresse se termine par `/devoirs/101`.
10. Remplacez `101` par `102` et validez. Que voyez-vous ?
11. Revenez dans le terminal et arrêtez l'application avec `Ctrl + C`.

## TP 2 · Premier déploiement

Votre Codespace s'est arrêté ? Rouvrez-le sur [github.com/codespaces](https://github.com/codespaces) : rien n'est perdu.

1. **Settings → Pages → Build and deployment → Source : GitHub Actions**.
2. Dans `site/index.html`, remplacez `PRÉNOM NOM` par votre prénom et votre nom. Le workflow ajoute lui-même le nom de votre dépôt sur la page.
3. Ouvrez `etapes/01-deploiement.yml` et lisez-le : chaque ligne est commentée. Puis activez-le :

```bash
mkdir -p .github/workflows
cp etapes/01-deploiement.yml .github/workflows/
git add .
git commit -m "Déployer mon site"
git push
```

4. Onglet **Actions** : ouvrez le run, puis l'adresse affichée sous *Publier le site*.

## TP 3 · Mettre une porte devant le déploiement

L'ancien workflow publie sans contrôle : on le retire et on branche le pipeline.

```bash
git rm .github/workflows/01-deploiement.yml
mkdir -p .github/workflows
cp etapes/02-pipeline.yml .github/workflows/
git add .
git commit -m "Activer le pipeline DevSecOps"
git push
```

Le nouveau workflow est lui aussi commenté ligne par ligne. Le run est rouge et rien n'est publié. Lisez les journaux, trouvez les **deux** défauts, puis corrigez-les sur une branche :

```bash
git switch -c correction/acces
# corrigez campus/app.py
python -m pytest -v
bandit -r campus -ll
git add .
git commit -m "Corriger l'accès et l'empreinte"
git push -u origin correction/acces
```

Ouvrez la Pull Request, attendez le vert, fusionnez : le site se met à jour tout seul.

## TP 4 · Le secret qui ne s'efface pas

```bash
git switch main
git pull
git switch -c tp/secret
python outils/fausse_cle.py
git add .
git commit -m "Ajouter la configuration"
git push -u origin tp/secret
```

Ouvrez la Pull Request : rouge. Supprimez le fichier et recommencez :

```bash
git rm campus/config.py
git commit -m "Supprimer la clé"
git push
```

Toujours rouge : pourquoi ? Fermez ensuite la Pull Request **sans la fusionner** et supprimez la branche.

## Preuves à rendre

Le travail est individuel : le dépôt, le site et les commits doivent être à votre nom.

- le lien de votre dépôt et l'adresse de votre site en ligne ;
- le lien de votre run **rouge** et celui de votre run **vert** ;
- le lien de votre Pull Request fusionnée ;
- trois phrases : quelle faille, quel contrôle l'a vue, quelle correction.

## Travailler sur votre ordinateur

Il faut Git, Python 3.10 ou plus, et VS Code.

```bash
git clone https://github.com/VOTRE-COMPTE/devsecops-lab-prenom-nom.git
cd devsecops-lab-prenom-nom
python -m venv .venv
```

Activez l'environnement : `source .venv/Scripts/activate` (Git Bash sous Windows) ou `source .venv/bin/activate` (Linux, macOS). Reprenez ensuite à l'étape 7 du TP 1.

À la fin de la séance, arrêtez votre Codespace : **github.com/codespaces → ⋯ → Stop codespace**.
