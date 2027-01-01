"""Encontra os temas mais parecidos entre si, com embeddings e FAISS."""

from functools import cache

import faiss

# Multilíngue: o all-MiniLM-L6-v2, treinado para inglês, quase não reconhece temas em português.
MODELO = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


@cache
def carregar_modelo():
    # Importado só aqui: carregar o PyTorch leva alguns segundos.
    from sentence_transformers import SentenceTransformer

    return SentenceTransformer(MODELO)


def agrupar_por_tema(textos, top_k=2):
    """Para cada tema, até `top_k` temas diferentes dele, do mais parecido ao menos parecido."""
    unicos = {}
    for texto in textos:
        unicos.setdefault(texto.casefold(), texto)
    temas = list(unicos.values())

    embeddings = carregar_modelo().encode(temas)
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)
    # Um vizinho a mais, porque o mais próximo de cada tema é ele mesmo.
    _, vizinhos = index.search(embeddings, min(top_k + 1, len(temas)))

    similares = {
        chave: [temas[j] for j in linha if j != i][:top_k]
        for i, (chave, linha) in enumerate(zip(unicos, vizinhos))
    }
    return [{"texto": texto, "similares": similares[texto.casefold()]} for texto in textos]
