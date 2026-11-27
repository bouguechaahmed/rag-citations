import sys
sys.stdout.reconfigure(encoding='utf-8')
from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer

EMB = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
client = QdrantClient(url='http://localhost:6333')

question = ' '.join(sys.argv[1:])
vec = EMB.encode(question).tolist()
for hit in client.query_points('docs', query=vec, limit=20).points:
    p = hit.payload
    print(f"{hit.score:.2f} | {p['source']} p.{p['page']} ({p['section']})")
    print('     ', p['text'][:150].replace('\n', ' '))