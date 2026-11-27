import re
import time
import unicodedata
from pathlib import Path

import requests

ARTICLES = [
    "Intelligence artificielle",
    "Apprentissage automatique",
    "Apprentissage profond",
    "Réseau de neurones artificiels",
    "Apprentissage supervisé",
    "Apprentissage non supervisé",
    "Apprentissage par renforcement",
    "Traitement automatique des langues",
    "Vision par ordinateur",
    "Test de Turing",
    "Histoire de l'intelligence artificielle",
    "Système expert",
    "Grand modèle de langage",
    "ChatGPT",
    "Réseau antagoniste génératif",
    "Biais algorithmique",
    "Éthique de l'intelligence artificielle",
    "Règlement sur l'intelligence artificielle",
    "Véhicule autonome",
    "Agent intelligent",
    "Singularité technologique",
    "Intelligence artificielle générale",
    "Perceptron",
    "Fouille de données",
    "Algorithme génétique",
]

API = "https://fr.wikipedia.org/w/api.php"
HEADERS = {"User-Agent": "rag-citations-student-project/1.0 (projet etudiant; python-requests)"}
CUT = re.compile(r"\n== (Notes et références|Voir aussi|Liens externes|Bibliographie) ==.*", re.S)
MIN_WORDS = 200


def slug(title):
    s = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def fetch(title):
    """Interroge Wikipédia, avec 3 essais. Retourne la page, ou None en cas d'échec."""
    params = {"action": "query", "prop": "extracts", "explaintext": 1,
              "titles": title, "redirects": 1, "format": "json", "formatversion": 2}
    for attempt in range(1, 4):
        try:
            resp = requests.get(API, params=params, headers=HEADERS, timeout=30)
            if resp.status_code == 200:
                return resp.json()["query"]["pages"][0]
            print(f"  réponse {resp.status_code}, nouvel essai ({attempt}/3)...")
        except (requests.RequestException, ValueError, KeyError) as err:
            print(f"  problème ({type(err).__name__}), nouvel essai ({attempt}/3)...")
        time.sleep(5 * attempt)  # pause de plus en plus longue : 5 s, 10 s, 15 s
    return None


Path("data").mkdir(exist_ok=True)
ok = 0
failed = []
for title in ARTICLES:
    path = Path("data", slug(title) + ".md")
    if path.exists():
        print(f"DÉJÀ LÀ : {path.name}")
        ok += 1
        continue

    page = fetch(title)
    if page is None:
        print("ÉCHEC :", title)
        failed.append(title)
        continue
    if page.get("missing") or not page.get("extract"):
        print("INTROUVABLE :", title)
        continue

    text = CUT.sub("", page["extract"]).strip()
    n_words = len(text.split())
    if n_words < MIN_WORDS:
        print(f"TROP COURT ({n_words} mots) :", title)
        continue

    url = "https://fr.wikipedia.org/wiki/" + page["title"].replace(" ", "_")
    header = f"# {page['title']}\n\nSource : {url} (licence CC BY-SA 4.0)\n\n"
    path.write_text(header + text, encoding="utf-8")
    print(f"OK : {path.name} ({n_words} mots)")
    ok += 1
    time.sleep(2)  # pause plus longue entre deux articles

print(f"\n{ok} articles disponibles sur {len(ARTICLES)}")
if failed:
    print("À relancer :", failed)