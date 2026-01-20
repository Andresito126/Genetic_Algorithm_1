import math
import matplotlib.pyplot as plt
import numpy as np
class OptimizadorIA:


    def __init__ (self, a, b, res_problema):
        self.a = a
        self.b = b
        self.rango = b - a
        self.res_problema = res_problema

        self.bits, self.res_sistema, self.puntos_problema = self.calculos()

    def calculos(self):
        
        puntos_problema = (self.rango / self.res_problema) + 1
        num_bits = math.ceil(math.log2(puntos_problema))
        res_sistema = self.rango / (2**num_bits - 1)

        return num_bits, res_sistema,puntos_problema

    def binario_decimal(self, binstring):
        # sacar el indice i 
        return int(binstring, 2)


    def fenotipo(self, binstring):
        i = self.binario_decimal(binstring)
        valor_real = self.a + (i * self.res_sistema)
        return valor_real
    
    def funcion(self, x):
        return x * np.sin(10 * np.pi * x) + 1
    
    def graficar(self, fenotipo_individuo=None):
        # creacion de rangos de puntos 
        x = np.linspace(self.a, self.b, 1000)
        y = self.funcion(x)

        plt.figure(figsize=(10, 6))
        plt.plot(x, y, label="Función Objetivo", color='blue', alpha=0.6)

        #para cuando le pasemos el fenotipo
        if fenotipo_individuo is not None:
            y_ind = self.funcion(fenotipo_individuo)
            plt.scatter(fenotipo_individuo, y_ind, color='red', s=100, label="Individuo", zorder=5)
            plt.annotate(f'Fenotipo: {fenotipo_individuo:.4f}', (fenotipo_individuo, y_ind))

        plt.xlabel("x")
        plt.legend()
        plt.grid(True)
        plt.show()





IA = OptimizadorIA(a=20, b=22, res_problema=0.25)

print(f"puntos problema: {IA.puntos_problema}")
print(f"bits: {IA.bits}")
print(f"resolucion del sistema: {IA.res_sistema}")

cromosoma = "0110"
resultado = IA.fenotipo(cromosoma)

print(f"el fenotipo es: {resultado}")

IA.graficar(resultado)