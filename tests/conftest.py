import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import numpy as np
import pytest


class OllamaFalso:
    """Um servidor de verdade, na máquina local, que responde como o Ollama."""

    def __init__(self):
        self.pedidos, self.temas, self.conteudo, self.status = [], {}, None, 200
        falso = self

        class Rota(BaseHTTPRequestHandler):
            def do_POST(self):
                pedido = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                falso.pedidos.append(pedido)
                texto = pedido["messages"][0]["content"]
                tema = next((t for titulo, t in falso.temas.items() if titulo in texto), "Outros")
                conteudo = json.dumps({"tema": tema}) if falso.conteudo is None else falso.conteudo
                corpo = {"model": "x", "done": True, "message": {"role": "assistant", "content": conteudo}}
                dados = json.dumps(corpo if falso.status == 200 else {"error": "erro"}).encode()
                self.send_response(falso.status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(dados)))
                self.end_headers()
                self.wfile.write(dados)

            def log_message(self, *args):
                pass

        self.servidor = ThreadingHTTPServer(("127.0.0.1", 0), Rota)
        self.url = f"http://127.0.0.1:{self.servidor.server_port}"
        threading.Thread(target=self.servidor.serve_forever, daemon=True).start()

    def parar(self):
        self.servidor.shutdown()
        self.servidor.server_close()


@pytest.fixture
def ollama(monkeypatch):
    falso = OllamaFalso()
    monkeypatch.setattr("classifier_local.OLLAMA_URL", falso.url, raising=False)
    yield falso
    falso.parar()


class ModeloFalso:
    """Posições escolhidas à mão no lugar do MiniLM. A busca usa o FAISS de verdade."""

    POSICOES = {"Música": 0.0, "Shows": 0.1, "Dança": 0.3, "Tecnologia": 5.0, "Games": 5.2}

    def encode(self, textos):
        return np.array([[self.POSICOES[texto], 0.0] for texto in textos], dtype="float32")


@pytest.fixture
def modelo(monkeypatch):
    monkeypatch.setattr("embedder.carregar_modelo", ModeloFalso, raising=False)


@pytest.fixture
def youtube(monkeypatch):
    """Troca só a ida à internet. As estruturas são as que o yt-dlp devolve para um canal."""

    class Falso:
        resposta, erro, opcoes = None, None, None

    class YoutubeDL:
        def __init__(self, opcoes):
            Falso.opcoes = opcoes

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def extract_info(self, url, download):
            if Falso.erro:
                raise Falso.erro
            return Falso.resposta

    monkeypatch.setattr("crawler.yt_dlp.YoutubeDL", YoutubeDL)
    return Falso
