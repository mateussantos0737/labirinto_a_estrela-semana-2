from src.labirinto import Labirinto
from src.visualizador import Visualizador


def main():
    labirinto = Labirinto(
        [[0, 0, 0], [0, 1, 0], [0, 0, 0]],
        (0, 0),
        (2, 2),
    )
    Visualizador().mostrar(labirinto)


if __name__ == "__main__":
    main()
