from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

modelo = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')

def agrupar_por_tema(textos, top_k=3):
    embeddings = modelo.encode(textos)
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)
    
    temas_agrupados = []
    for i, emb in enumerate(embeddings):
        D, I = index.search(np.array([emb]), top_k)
        temas_agrupados.append({
            "texto": textos[i],
            "similares": [textos[j] for j in I[0] if j != i]
        })
    return temas_agrupados
