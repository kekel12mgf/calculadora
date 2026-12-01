import unittest
from src.calculadora import somar, subtrair, multiplicar, dividir


class TestCalculadora(unittest.TestCase):

    def test_somar(self):
        self.assertEqual(somar(2, 3), 5)

    def test_subtrair(self):
        self.assertEqual(subtrair(10, 4), 6)

    def test_multiplicar(self):
        self.assertEqual(multiplicar(3, 4), 12)

    def test_dividir(self):
        self.assertEqual(dividir(8, 2), 4)

    def test_dividir_por_zero(self):
        with self.assertRaises(ValueError):
            dividir(5, 0)
