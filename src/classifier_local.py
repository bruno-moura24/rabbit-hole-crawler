"""Classifica o tema de cada título com um modelo local, pelo Ollama."""

import json
import os

import httpx
import ollama

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")

# O Ollama obriga o modelo a responder neste formato.
FORMATO = {"type": "object", "properties": {"tema": {"type": "string"}}, "required": ["tema"]}


class FalhaDoModelo(Exception):
    """Problema explicado para quem está usando o programa."""


def classificar_com_ollama(textos, modelo="mistral"):
    cliente = ollama.Client(host=OLLAMA_URL, timeout=300)
    return [{"conteudo": texto, "tema": classificar(cliente, modelo, texto)} for texto in textos]


def classificar(cliente, modelo, texto):
    prompt = f"""
Dado o conteúdo abaixo, classifique-o com o tema principal em **1 ou 2 palavras**. Exemplos:

- "Review do iPhone 15 Pro Max" → Tecnologia
- "Podcast sobre autoconhecimento" → Desenvolvimento Pessoal
- "Cortes do Flow Podcast com Monark" → Podcast
- "A história do Bitcoin" → Criptomoedas

Responda em JSON, com o tema no campo "tema".

Conteúdo:
"{texto}"
"""
    try:
        resposta = cliente.chat(
            model=modelo,
            messages=[{"role": "user", "content": prompt}],
            format=FORMATO,
            options={"temperature": 0, "num_predict": 100},
        )
    except httpx.TimeoutException as erro:
        raise FalhaDoModelo("O modelo demorou demais para responder. Tente um modelo menor.") from erro
    except (ConnectionError, httpx.TransportError) as erro:
        raise FalhaDoModelo("Não consegui falar com o Ollama. Confira se ele está aberto.") from erro
    except ollama.ResponseError as erro:
        if erro.status_code == 404:
            raise FalhaDoModelo(f"O modelo {modelo} não está instalado. Rode: ollama pull {modelo}") from erro
        raise FalhaDoModelo(f"O Ollama respondeu com erro {erro.status_code}.") from erro

    try:
        tema = json.loads(resposta.message.content)["tema"].strip(' ."')
    except (ValueError, KeyError, TypeError, AttributeError):
        tema = ""
    if not tema:
        raise FalhaDoModelo(f"O modelo não devolveu um tema para o título: {texto}")
    return tema
