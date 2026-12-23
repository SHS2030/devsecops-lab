"""TP 4 : simule l'erreur classique, une clé d'API écrite dans le code.

La clé est tirée au hasard : elle n'ouvre aucun service réel.
"""

import random
from pathlib import Path

ALPHABET = "bcfhjkmqvwxz2345679"
FICHIER = Path("campus/config.py")

cle = "".join(random.SystemRandom().choices(ALPHABET, k=40))
FICHIER.write_text(f'CLE_API_PAIEMENT = "{cle}"\n', encoding="utf-8")
print(f"Fausse clé écrite dans {FICHIER}")
