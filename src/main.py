import json
import sys
from pathlib import Path

from classifier_local import FalhaDoModelo, classificar_com_ollama
from crawler import FalhaNaColeta, coletar_youtube_titulos
from embedder import agrupar_por_tema

SAIDA = Path(__file__).parent.parent / "data" / "output.json"


def main():
    url = input("Informe a URL do canal do YouTube: ").strip()

    try:
        print("Coletando títulos...")
        titulos = coletar_youtube_titulos(url)

        print("Classificando temas com IA local...")
        resultados = classificar_com_ollama(titulos)
    except (FalhaNaColeta, FalhaDoModelo) as falha:
        sys.exit(f"❌ {falha}")

    print("Agrupando por similaridade semântica...")
    agrupados = agrupar_por_tema([r["tema"] for r in resultados])

    dados_finais = [
        {"titulo": r["conteudo"], "tema": r["tema"], "temas_semelhantes": grupo["similares"]}
        for r, grupo in zip(resultados, agrupados)
    ]

    SAIDA.parent.mkdir(exist_ok=True)
    SAIDA.write_text(json.dumps(dados_finais, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Finalizado! Resultados salvos em: {SAIDA}")


if __name__ == "__main__":
    main()
