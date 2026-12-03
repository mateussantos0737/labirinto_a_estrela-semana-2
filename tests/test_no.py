import unittest
from src.no import No


class TestNo(unittest.TestCase):
    def test_guarda_dados(self):
        pai = No((0, 0))
        no = No((0, 1), pai=pai, custo=1)
        self.assertEqual(no.posicao, (0, 1))
        self.assertIs(no.pai, pai)
        self.assertEqual(no.custo, 1)


if __name__ == "__main__":
    unittest.main()
