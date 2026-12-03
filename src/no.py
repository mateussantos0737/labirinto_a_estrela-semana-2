class No:
    """Estado da busca: posição, ligação com o pai e custo acumulado."""

    def __init__(self, posicao, pai=None, custo=0):
        self.posicao = posicao
        self.pai = pai
        self.custo = custo
