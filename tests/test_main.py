import json

import pytest

import main


@pytest.fixture
def saida(tmp_path, monkeypatch):
    arquivo = tmp_path / "data" / "output.json"
    monkeypatch.setattr(main, "SAIDA", arquivo, raising=False)
    monkeypatch.setattr("builtins.input", lambda _: " https://www.youtube.com/@canal ")
    monkeypatch.chdir(tmp_path)
    return arquivo


def test_do_canal_ao_arquivo(saida, youtube, ollama, modelo):
    youtube.resposta = {"_type": "playlist", "entries": [
        {"_type": "playlist", "title": "Canal - Videos", "entries": [{"title": "Show em SP"}, {"title": "iPhone novo"}]}
    ]}  # fmt: skip
    ollama.temas = {"Show em SP": "Música", "iPhone novo": "Tecnologia"}
    main.main()
    assert json.loads(saida.read_text(encoding="utf-8")) == [
        {"titulo": "Show em SP", "tema": "Música", "temas_semelhantes": ["Tecnologia"]},
        {"titulo": "iPhone novo", "tema": "Tecnologia", "temas_semelhantes": ["Música"]},
    ]


def test_falha_explica_o_motivo_e_mantem_o_resultado_anterior(saida, youtube, ollama, modelo):
    saida.parent.mkdir()
    saida.write_text("anterior", encoding="utf-8")
    youtube.resposta = {"_type": "playlist", "entries": [{"title": "Show em SP"}]}
    ollama.status = 404
    with pytest.raises(SystemExit, match="ollama pull"):
        main.main()
    assert saida.read_text(encoding="utf-8") == "anterior"
