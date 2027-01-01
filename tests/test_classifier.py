import pytest

import classifier_local
from classifier_local import classificar_com_ollama


def test_classifica_cada_titulo(ollama):
    ollama.temas = {"Show em SP": "Música", "iPhone novo": " Tecnologia. "}
    assert classificar_com_ollama(["Show em SP", "iPhone novo"]) == [
        {"conteudo": "Show em SP", "tema": "Música"},
        {"conteudo": "iPhone novo", "tema": "Tecnologia"},
    ]
    assert ollama.pedidos[0]["model"] == "mistral"


@pytest.mark.parametrize("conteudo", ["", "Música", "[]", '{"tema": ""}', '{"tema": 3}', '{"outro": "x"}'])
def test_resposta_sem_tema_e_uma_falha(ollama, conteudo):
    ollama.conteudo = conteudo
    with pytest.raises(classifier_local.FalhaDoModelo, match="Show em SP"):
        classificar_com_ollama(["Show em SP"])


@pytest.mark.parametrize(("status", "aviso"), [(404, "ollama pull mistral"), (500, "erro 500")])
def test_erros_do_ollama_sao_explicados(ollama, status, aviso):
    ollama.status = status
    with pytest.raises(classifier_local.FalhaDoModelo, match=aviso):
        classificar_com_ollama(["Show em SP"])


def test_ollama_fechado(monkeypatch):
    monkeypatch.setattr("classifier_local.OLLAMA_URL", "http://127.0.0.1:9", raising=False)
    with pytest.raises(classifier_local.FalhaDoModelo, match="Confira se ele está aberto"):
        classificar_com_ollama(["Show em SP"])
