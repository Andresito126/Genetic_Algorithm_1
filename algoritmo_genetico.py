import math
import matplotlib.pyplot as plt
import numpy as np
import random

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
    
    # def graficar(self, fenotipo_individuo=None):
    #     # creacion de rangos de puntos 
    #     x = np.linspace(self.a, self.b, 1000)
    #     y = self.funcion(x)

    #     plt.figure(figsize=(10, 6))
    #     plt.plot(x, y, label="Función Objetivo", color='blue', alpha=0.6)

    #     #para cuando le pasemos el fenotipo
    #     if fenotipo_individuo is not None:
    #         y_ind = self.funcion(fenotipo_individuo)
    #         plt.scatter(fenotipo_individuo, y_ind, color='red', s=100, label="Individuo", zorder=5)
    #         plt.annotate(f'Fenotipo: {fenotipo_individuo:.4f}', (fenotipo_individuo, y_ind))

    #     plt.xlabel("x")
    #     plt.legend()
    #     plt.grid(True)
        # plt.show()





IA = OptimizadorIA(a=20, b=22, res_problema=0.25)

print(f"puntos problema: {IA.puntos_problema}")
print(f"bits: {IA.bits}")
print(f"resolucion del sistema: {IA.res_sistema}")

# cromosoma = "0110"
# resultado = IA.fenotipo(cromosoma)

# print(f"el fenotipo es: {resultado}")

# IA.graficar(resultado)

print("\n --------------------------")

                            #Paso 1 : crear la poblacion inicial 
def paso_1_crear_poblacion(bits, P_max):
    poblacion = []

    for _ in range(P_max):
        individuo = ""
        for _ in range(bits):
            individuo += str(random.randint(0, 1))
        poblacion.append(individuo)

    return poblacion

                            #Paso 2 Evaluar la poblacion

#de que tengamos la poblacion vamos a ir a sacar su numero real = fenotipo o sea pasar de binario a decimal,
# conitnuamnte esos fenotipo vamos a sacar su fitnes, evaluar, 
# vamos agarrar cada fenotipo y lo meeteremos en la x de la funcion que tenemos no
# y el resultado es el fitnes de cada individuo

#y cula es le mjor fitnes?
#maximizar  = mayor fitness

#minimizar = menor fitness

def paso_2_evaluar_poblacion(poblacion, optimizador):


    poblacion_evaluada = []

    for individuo in poblacion:
        fenotipo = optimizador.fenotipo(individuo)
        fitness = optimizador.funcion(fenotipo)
        poblacion_evaluada.append((individuo, fitness))

    return poblacion_evaluada


                           #Paso 3 generar parejas todos con todos
def paso_3_generar_parejas_todos_con_todos(poblacion_evaluada, P_cruza):

    parejas = []
    n = len(poblacion_evaluada)

    for i in range(n):
        for j in range(i + 1, n):  
            p = random.uniform(0, 1)

            if p <= P_cruza:
                padre1 = poblacion_evaluada[i][0]
                padre2 = poblacion_evaluada[j][0]
                parejas.append((padre1, padre2))

    return parejas


                          #Paso 4 Cruza un punto
#pos = U(1, #bits − 1)
# de U es el num aleatorio 
def paso_4_cruza_un_punto(parejas, bits):

    hijos = []

    for padre1, padre2 in parejas:
        pos = random.randint(1, bits - 1)

        hijo1 = padre1[:pos] + padre2[pos:]
        hijo2 = padre2[:pos] + padre1[pos:]

        hijos.append(hijo1)
        hijos.append(hijo2)

    return hijos


                    # 5 mutacion
def paso_5_mutacion(hijos, P_ind, P_gen):

    hijos_mutados = []

    for hijo in hijos:
        # decidir si el individuo muta
        if random.random() <= P_ind:
            nuevo = ""
            for bit in hijo:
                # decidir si el bit muta
                if random.random() <= P_gen:
                    nuevo += '1' if bit == '0' else '0'
                else:
                    nuevo += bit
            hijos_mutados.append(nuevo)
        else:
            hijos_mutados.append(hijo)

    return hijos_mutados

                    # 6 poda
def paso_6_poda(padres, hijos, optimizador, P_max, maximize):


    poblacion = padres + hijos

    poblacion_eval = [
        (ind, optimizador.funcion(optimizador.fenotipo(ind)))
        for ind in poblacion
    ]

    # ordenar según el objetivo
    poblacion_eval.sort(
        key=lambda x: x[1],
        reverse=maximize
    )

    nueva_poblacion = []

    # elitismo
    nueva_poblacion.append(poblacion_eval[0][0])
    poblacion_eval.pop(0)

    while len(nueva_poblacion) < P_max:
        pos = random.randint(0, len(poblacion_eval) - 1)
        nueva_poblacion.append(poblacion_eval[pos][0])
        poblacion_eval.pop(pos)

    return nueva_poblacion





if __name__ == "__main__":

    IA = OptimizadorIA(a=20, b=22, res_problema=0.25)

    P_max = 5
    P_cruza = 0.7
    P_ind = 0.3
    P_gen = 0.1
    Maximize = True 


    # 1 Poblaciom
    poblacion = paso_1_crear_poblacion(IA.bits, P_max)

    print("Población inicial:")
    for ind in poblacion:
        # EL FENOTIPO DE CADA INDIVIDUO BITS A NUM REALES
        print(ind, "->", IA.fenotipo(ind))
    

    # 2 evaluacion
    poblacion_eval = paso_2_evaluar_poblacion(poblacion, IA)

    print("Población evaluada:")
    for ind, fit in poblacion_eval:
        print(ind, "fitness =", fit)

    # 3 generar parejas


    parejas = paso_3_generar_parejas_todos_con_todos(poblacion_eval, P_cruza)

    print("\nParejas generadas:")
    
    for p1, p2 in parejas:
        print(p1, "x", p2)

# hijos
    hijos = paso_4_cruza_un_punto(parejas, IA.bits)

    print("\nHijos generados:")
    for h in hijos:
        print(h, "->", IA.fenotipo(h))

#muta
    nueva_poblacion = paso_5_mutacion(hijos, P_ind, P_gen)

    print("\nNueva poblacion con hijos mutados:")
    for ind in nueva_poblacion:
        print(ind, "->", IA.fenotipo(ind))

#poda

# PASO 6: poda
    poblacion = paso_6_poda( padres=poblacion, hijos=nueva_poblacion, optimizador=IA, P_max=P_max, maximize=Maximize)

    print("\nPoblación después de la poda:")
    for ind in poblacion:
        fit = IA.funcion(IA.fenotipo(ind))
        print(ind, "fitness =", fit)
    



    



