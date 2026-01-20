import random

def paso_1_crear_poblacion(bits, P_max):
    return [''.join(str(random.randint(0, 1)) for _ in range(bits))
            for _ in range(P_max)]

def paso_2_evaluar_poblacion(poblacion, optimizador):
    return [(ind, optimizador.funcion(optimizador.fenotipo(ind)))
            for ind in poblacion]

def paso_3_generar_parejas_todos_con_todos(poblacion_evaluada, P_cruza):
    parejas = []
    n = len(poblacion_evaluada)
    for i in range(n):
        for j in range(i + 1, n):
            if random.random() <= P_cruza:
                parejas.append((poblacion_evaluada[i][0],
                                 poblacion_evaluada[j][0]))
    return parejas

def paso_4_cruza_un_punto(parejas, bits):
    hijos = []
    for p1, p2 in parejas:
        pos = random.randint(1, bits - 1)
        hijos.append(p1[:pos] + p2[pos:])
        hijos.append(p2[:pos] + p1[pos:])
    return hijos

def paso_5_mutacion(hijos, P_ind, P_gen):
    mutados = []
    for h in hijos:
        if random.random() <= P_ind:
            nuevo = ''.join(
                ('1' if bit == '0' else '0') if random.random() <= P_gen else bit
                for bit in h
            )
            mutados.append(nuevo)
        else:
            mutados.append(h)
    return mutados

def paso_6_poda(padres, hijos, optimizador, P_max, maximize):
    poblacion = padres + hijos
    evals = [(i, optimizador.funcion(optimizador.fenotipo(i)))
             for i in poblacion]

    evals.sort(key=lambda x: x[1], reverse=maximize)

    # elitismo
    nueva = [evals.pop(0)[0]] 

    while len(nueva) < P_max:
        pos = random.randint(0, len(evals) - 1)
        nueva.append(evals.pop(pos)[0])

    return nueva
