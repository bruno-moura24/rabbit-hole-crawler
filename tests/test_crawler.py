import pytest
from yt_dlp.utils import DownloadError

import crawler


def video(titulo):
    return {"_type": "url", "ie_key": "Youtube", "title": titulo}


def aba(nome, *titulos):
    return {"_type": "playlist", "title": f"Canal - {nome}", "entries": [video(titulo) for titulo in titulos]}


def test_endereco_do_canal_devolve_videos_e_nao_o_nome_das_abas(youtube):
    youtube.resposta = {"_type": "playlist", "entries": [aba("Videos", "A", "B"), aba("Live", "C"), aba("Shorts", "D")]}
    assert crawler.coletar_youtube_titulos("https://www.youtube.com/@canal", limite=3) == ["A", "B", "C"]


def test_aba_de_videos_ignora_itens_sem_titulo(youtube):
    youtube.resposta = {"_type": "playlist", "entries": [video("A"), video(None), video("B")]}
    assert crawler.coletar_youtube_titulos("https://www.youtube.com/@canal/videos") == ["A", "B"]


def test_busca_so_a_quantidade_pedida(youtube):
    youtube.resposta = {"_type": "playlist", "entries": [video("A")]}
    crawler.coletar_youtube_titulos("https://www.youtube.com/@canal", limite=7)
    assert youtube.opcoes["playlistend"] == 7


def test_canal_que_nao_abre_e_uma_falha(youtube):
    youtube.erro = DownloadError("HTTP Error 404")
    with pytest.raises(crawler.FalhaNaColeta, match="Confira o endereço"):
        crawler.coletar_youtube_titulos("https://www.youtube.com/@naoexiste")


def test_canal_sem_videos_e_uma_falha(youtube):
    youtube.resposta = {"_type": "playlist", "entries": []}
    with pytest.raises(crawler.FalhaNaColeta, match="Nenhum título"):
        crawler.coletar_youtube_titulos("https://www.youtube.com/@vazio")
