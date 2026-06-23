import unittest
from calculadora import somar, dividir


class TestCalculadora(unittest.TestCase):

    def test_soma(self):
        self.assertEqual(somar(10, 5), 15)

    def test_divisao(self):
        self.assertEqual(dividir(20, 4), 5)


if __name__ == "__main__":
    unittest.main()