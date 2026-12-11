import os

import requests
from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer

OLLAMA_URL = 'http://localhost:11434/api/chat'
LLM_MODEL = os.getenv('LLM_MODEL', 'qwen2.5:7b')
COLLECTION = 'docs'

EMB = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
client = QdrantClient(url='http://localhost:6333')

SYSTEM = (
    "Tu réponds uniquement à partir des passages fournis. "
    "Cite chaque information avec [nom_du_fichier, p.N]. "
    "Si les passages ne contiennent pas la réponse, réponds exactement : "
    "Je ne trouve pas l'information dans les documents."
)


def retrieve(question, k=5, collection=COLLECTION):
    """Renvoie les k passages les plus proches de la question."""
    vec = EMB.encode(question).tolist()
    hits = client.query_points(collection, query=vec, limit=k).points
    return [h.payload for h in hits]


def answer(question, k=5, collection=COLLECTION):
    """Renvoie (texte de la réponse, liste des passages utilisés)."""
    passages = retrieve(question, k, collection)
    context = '\n\n'.join(
        f"[{p['source']}, p.{p['page']}]\n{p['text']}" for p in passages
    )
    user = f"Passages :\n{context}\n\nQuestion : {question}"
    r = requests.post(
        OLLAMA_URL,
        json={
            'model': LLM_MODEL,
            'messages': [
                {'role': 'system', 'content': SYSTEM},
                {'role': 'user', 'content': user},
            ],
            'stream': False,
            'options': {'temperature': 0, 'num_ctx': 8192},
        },
        timeout=600,
    )
    r.raise_for_status()
    return r.json()['message']['content'], passages


if __name__ == '__main__':
    import sys

    sys.stdout.reconfigure(encoding='utf-8')
    q = ' '.join(sys.argv[1:])
    text, passages = answer(q)
    print(text)
    print('\n--- Passages utilisés ---')
    for p in passages:
        print(f"{p['source']} p.{p['page']} ({p['section']})")