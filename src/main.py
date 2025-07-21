from crawler import coletar_youtube_titulos
from classifier_local import classificar_com_ollama
from embedder import agrupar_por_tema
from pathlib import Path
import json

def main():
    url = input("Informe a URL do canal do YouTube: ").strip()

    print("Coletando títulos...")
    titulos = coletar_youtube_titulos(url)
    if not titulos:
        print("❌ Nenhum título encontrado.")
        return

    print("Classificando temas com IA local...")
    resultados = classificar_com_ollama(titulos)

    print("Agrupando por similaridade semântica...")
    agrupados = agrupar_por_tema([r["tema"] for r in resultados])

    dados_finais = []
    for i, r in enumerate(resultados):
        dados_finais.append({
            "titulo": r["conteudo"],
            "tema": r["tema"],
            "temas_semelhantes": agrupados[i]["similares"]
        })

    Path("data").mkdir(exist_ok=True)
    with open("data/output.json", "w", encoding="utf-8") as f:
        json.dump(dados_finais, f, ensure_ascii=False, indent=2)

    print("✅ Finalizado! Resultados salvos em: data/output.json")

if __name__ == "__main__":
    main()
