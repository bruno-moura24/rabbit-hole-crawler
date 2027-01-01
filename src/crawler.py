"""Coleta os títulos dos vídeos de um canal do YouTube."""

from itertools import islice

import yt_dlp


class FalhaNaColeta(Exception):
    """Problema explicado para quem está usando o programa."""


def coletar_youtube_titulos(url_canal, limite=10):
    opcoes = {"quiet": True, "no_warnings": True, "extract_flat": True, "playlistend": limite}
    try:
        with yt_dlp.YoutubeDL(opcoes) as ydl:
            info = ydl.extract_info(url_canal, download=False)
    except yt_dlp.utils.DownloadError as erro:
        raise FalhaNaColeta("Não consegui ler o canal. Confira o endereço e a conexão com a internet.") from erro

    titulos = list(islice(listar_titulos(info), limite))
    if not titulos:
        raise FalhaNaColeta("Nenhum título encontrado nesse endereço.")
    return titulos


def listar_titulos(lista):
    """O endereço de um canal traz abas (vídeos, ao vivo, shorts), e os vídeos ficam dentro delas."""
    for item in lista.get("entries") or []:
        if item.get("entries") is not None:
            yield from listar_titulos(item)
        elif item.get("title"):
            yield item["title"]
