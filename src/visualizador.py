class Visualizador:
    """Apresenta um labirinto simples no terminal."""

    def mostrar(self, labirinto, caminho=None):
        caminho = set(caminho or [])
        for linha_idx, linha in enumerate(labirinto.grade):
            simbolos = []
            for coluna_idx, celula in enumerate(linha):
                pos = (linha_idx, coluna_idx)
                if pos == labirinto.inicio:
                    simbolos.append("S")
                elif pos == labirinto.objetivo:
                    simbolos.append("G")
                elif celula == 1:
                    simbolos.append("#")
                elif pos in caminho:
                    simbolos.append("*")
                else:
                    simbolos.append(".")
            print(" ".join(simbolos))
