import unittest
from src.labirinto import Labirinto


class TestLabirinto(unittest.TestCase):
    def setUp(self):
        self.labirinto = Labirinto(
            [[0, 0, 0], [0, 1, 0], [0, 0, 0]],
            (0, 0),
            (2, 2),
        )

    def test_inicio_e_objetivo_guardados(self):
        self.assertEqual(self.labirinto.inicio, (0, 0))
        self.assertEqual(self.labirinto.objetivo, (2, 2))

    def test_posicao_livre_valida(self):
        self.assertTrue(self.labirinto.posicao_valida((0, 1)))

    def test_obstaculo_invalido(self):
        self.assertFalse(self.labirinto.posicao_valida((1, 1)))

    def test_posicao_fora_da_grade_invalida(self):
        self.assertFalse(self.labirinto.posicao_valida((-1, 0)))
        self.assertFalse(self.labirinto.posicao_valida((3, 0)))

    def test_vizinhos_excluem_obstaculo(self):
        vizinhos = self.labirinto.vizinhos((1, 0))
        self.assertIn((0, 0), vizinhos)
        self.assertIn((2, 0), vizinhos)
        self.assertNotIn((1, 1), vizinhos)


if __name__ == "__main__":
    unittest.main()
