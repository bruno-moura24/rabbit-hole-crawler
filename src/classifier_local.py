import subprocess
import json

def classificar_com_ollama(textos, modelo="mistral"):
    resultados = []
    for texto in textos:
        prompt = f"""
Dado o conteúdo abaixo, classifique-o com o tema principal em **1 ou 2 palavras**. Exemplos:

- "Review do iPhone 15 Pro Max" → Tecnologia
- "Podcast sobre autoconhecimento" → Desenvolvimento Pessoal
- "Cortes do Flow Podcast com Monark" → Podcast
- "A história do Bitcoin" → Criptomoedas

Conteúdo:
"{texto}"
Tema:
"""
        comando = ["ollama", "run", modelo, prompt]
        resultado = subprocess.run(comando, capture_output=True, text=True, encoding="utf-8", errors="ignore")
        resposta = resultado.stdout.strip()
        resultados.append({
            "conteudo": texto,
            "tema": resposta
        })
    return resultados