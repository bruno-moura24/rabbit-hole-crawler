from embedder import agrupar_por_tema


def similares(temas, **opcoes):
    return [item["similares"] for item in agrupar_por_tema(temas, **opcoes)]


def test_devolve_os_temas_mais_proximos_em_ordem(modelo):
    assert similares(["Dança", "Tecnologia", "Música", "Shows"])[0] == ["Shows", "Música"]
    assert similares(["Dança", "Tecnologia", "Música", "Shows"], top_k=1)[1] == ["Dança"]


def test_tema_repetido_nao_e_semelhante_a_si_mesmo(modelo):
    assert similares(["Música", "Música", "Música", "Games"]) == [["Games"], ["Games"], ["Games"], ["Música"]]


def test_poucos_temas_nao_inventam_semelhantes(modelo):
    assert similares(["Música"]) == [[]]
    assert similares(["Música", "Games"]) == [["Games"], ["Música"]]


def test_diferenca_de_maiusculas_e_o_mesmo_tema(modelo):
    assert similares(["Música", "música", "Games"]) == [["Games"], ["Games"], ["Música"]]
