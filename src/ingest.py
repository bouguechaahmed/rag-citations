import re
import uuid
from pathlib import Path

from pypdf import PdfReader
from qdrant_client import QdrantClient, models
from sentence_transformers import SentenceTransformer

EMB = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')  # 384 dimensions
client = QdrantClient(url='http://localhost:6333')
COLLECTION = 'docs'

HEADING = re.compile(r'^== (.+?) ==\s*$', re.M)  # titres de niveau 2 : "== Histoire =="


def split_sections(text):
    """Découpe un texte Wikipédia en [(titre, contenu)] selon les titres de niveau 2."""
    sections = []
    title, prev_end = 'Introduction', 0
    for m in HEADING.finditer(text):
        sections.append((title, text[prev_end:m.start()].strip()))
        title, prev_end = m.group(1), m.end()
    sections.append((title, text[prev_end:].strip()))
    return [(t, c) for t, c in sections if c]


def make_pages(sections, min_words=150):
    """Regroupe les sections trop courtes pour obtenir des pseudo-pages de taille correcte."""
    pages, title, buffer = [], None, []
    for sec_title, content in sections:
        if title is None:
            title = sec_title
        buffer.append(content if sec_title == 'Introduction' else f'{sec_title}\n{content}')
        if sum(len(b.split()) for b in buffer) >= min_words:
            pages.append((title, '\n\n'.join(buffer)))
            title, buffer = None, []
    if buffer:  # reste trop court : on l'ajoute à la dernière page
        rest = '\n\n'.join(buffer)
        if pages:
            t, c = pages[-1]
            pages[-1] = (t, c + '\n\n' + rest)
        else:
            pages.append((title, rest))
    return [(i + 1, t, c) for i, (t, c) in enumerate(pages)]


def load_pages(path):
    """Retourne une liste de (numero_de_page, titre_de_section, texte)."""
    if path.suffix == '.pdf':
        reader = PdfReader(str(path))
        return [(i + 1, None, p.extract_text() or '') for i, p in enumerate(reader.pages)]
    text = path.read_text(encoding='utf-8')
    return make_pages(split_sections(text))


def chunk(text, size=300, overlap=50):
    """Découpe en passages de `size` mots, avec `overlap` mots de chevauchement."""
    words = text.split()
    for i in range(0, len(words), size - overlap):
        yield ' '.join(words[i:i + size])
        if i + size >= len(words):  # le dernier passage couvre déjà la fin du texte
            break


def main():
    # 1. Découper tous les documents
    records = []
    for path in sorted(Path('data').glob('*')):
        if path.suffix not in {'.pdf', '.md'}:
            continue
        n_before = len(records)
        for page, section, text in load_pages(path):
            for piece in chunk(text):
                records.append({'source': path.name, 'page': page,
                                'section': section, 'text': piece})
        print(f'{path.name}: {len(records) - n_before} passages')

    # 2. Calculer tous les vecteurs d'un coup (beaucoup plus rapide qu'un par un)
    vectors = EMB.encode([r['text'] for r in records], batch_size=32, show_progress_bar=True)

    # 3. Recréer la collection (évite les doublons quand on relance)
    if client.collection_exists(COLLECTION):
        client.delete_collection(COLLECTION)
    client.create_collection(
        COLLECTION,
        vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE))

    # 4. Envoyer à Qdrant par paquets de 100
    points = [models.PointStruct(id=str(uuid.uuid4()), vector=v.tolist(), payload=r)
              for v, r in zip(vectors, records)]
    for i in range(0, len(points), 100):
        client.upsert(COLLECTION, points=points[i:i + 100])
    print(len(points), 'passages indexés')


if __name__ == '__main__':
    main()