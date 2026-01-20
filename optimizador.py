import math
import numpy as np

class OptimizadorIA:

    def __init__(self, a, b, res_problema):
        self.a = a
        self.b = b
        self.rango = b - a
        self.res_problema = res_problema
        self.bits, self.res_sistema, self.puntos_problema = self.calculos()

    def calculos(self):
        puntos_problema = (self.rango / self.res_problema) + 1
        num_bits = math.ceil(math.log2(puntos_problema))
        res_sistema = self.rango / (2**num_bits - 1)
        return num_bits, res_sistema, puntos_problema

    def binario_decimal(self, binstring):
        return int(binstring, 2)

    def fenotipo(self, binstring):
        i = self.binario_decimal(binstring)
        return self.a + (i * self.res_sistema)

    def funcion(self, x):
        return x * np.sin(10 * np.pi * x) + 1
