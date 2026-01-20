import matplotlib.pyplot as plt
from optimizador import OptimizadorIA
from operadores import *
if __name__ == "__main__":

    IA = OptimizadorIA(a=20, b=22, res_problema=0.25)

    print(f"puntos problema: {IA.puntos_problema}")
    print(f"bits: {IA.bits}")
    print(f"resolucion del sistema: {IA.res_sistema}")
    print("\n --------------------------")

    P_max = 5
    P_cruza = 0.7
    P_ind = 0.3
    P_gen = 0.1
    Maximize = True
    generaciones = 2

    mejor_fitness_por_gen = []

    # 1 poblacion inicial
    poblacion = paso_1_crear_poblacion(IA.bits, P_max)

    print("poblacion inicial:")
    for ind in poblacion:
        print(ind, "->", IA.fenotipo(ind))

    
    for g in range(generaciones):

        print(f"\n GENER {g} --------------------------------------")

        # 2 evaluacion
        poblacion_eval = paso_2_evaluar_poblacion(poblacion, IA)

        print("Población evaluada:")
        for ind, fit in poblacion_eval:
            print(ind, "fitness =", fit)

        # guardar mejor fitness
        fitness_vals = [fit for _, fit in poblacion_eval]
        mejor = max(fitness_vals) if Maximize else min(fitness_vals)
        mejor_fitness_por_gen.append(mejor)

        print(" mejor fitness de la generación:", mejor)

        # 3 generar parejas
        parejas = paso_3_generar_parejas_todos_con_todos(
            poblacion_eval, P_cruza
        )

        print("\nParejas generadas:")
        for p1, p2 in parejas:
            print(p1, "x", p2)

        # 4 Cruza
        hijos = paso_4_cruza_un_punto(parejas, IA.bits)

        print("\nHijos generados:")
        for h in hijos:
            print(h, "->", IA.fenotipo(h))

        # 5 Mutación
        nueva_poblacion = paso_5_mutacion(hijos, P_ind, P_gen)

        print("\nNueva poblacion con hijos mutados:")
        for ind in nueva_poblacion:
            print(ind, "->", IA.fenotipo(ind))

        # 6 Poda
        poblacion = paso_6_poda(
            padres=poblacion,
            hijos=nueva_poblacion,
            optimizador=IA,
            P_max=P_max,
            maximize=Maximize
        )

        print("\nPoblación despues de la poda:")
        for ind in poblacion:
            fit = IA.funcion(IA.fenotipo(ind))
            print(ind, "fitness =", fit)

    
    plt.figure()
    plt.plot(mejor_fitness_por_gen)
    plt.xlabel("Generacion")
    plt.ylabel("Mejor fitness")
    plt.title("Evolución del algoritmoo")
    plt.grid(True)
    plt.show()
