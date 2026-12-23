"""Données fictives du portail : aucun vrai étudiant, aucun vrai devoir."""

ETUDIANTS = {
    "awa": "Awa Ndiaye",
    "binta": "Binta Diop",
}

DEVOIRS = {
    101: {
        "proprietaire": "awa",
        "titre": "Plan d'adressage IP",
        "note": "14/20",
        "contenu": "Découpage du réseau 10.10.0.0/16 en quatre VLAN.",
    },
    102: {
        "proprietaire": "binta",
        "titre": "Audit d'un pare-feu",
        "note": "17/20",
        "contenu": "Analyse des règles et proposition de durcissement.",
    },
}
