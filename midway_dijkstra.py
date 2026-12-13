"""Acessibilidade Midway — rotas de menor distância no Midway Mall com Dijkstra."""

import heapq

# =========================================================
# FUNÇÃO DA HEURÍSTICA
# =========================================================
# Fórmula do artigo antigo:
# custo = (distancia * 20) / (acessibilidade * 80)
# Fórmula de custo atual (APENAS DISTÂNCIA)

def calcular_custo(distancia):
    return (distancia)


# =========================================================
# ALGORITMO DE DIJKSTRA
# =========================================================

def dijkstra(grafo, origem, destino):

    fila = [(0, origem, [])]
    visitados = set()

    while fila:

        custo_atual, no_atual, caminho = heapq.heappop(fila)

        if no_atual in visitados:
            continue

        visitados.add(no_atual)

        caminho = caminho + [no_atual]

        # Se chegou ao destino
        if no_atual == destino:
            return custo_atual, caminho

        # Percorre vizinhos
        for vizinho, distancia in grafo[no_atual]:

            if vizinho not in visitados:

                custo_aresta = calcular_custo(
                    distancia
                )

                novo_custo = custo_atual + custo_aresta

                heapq.heappush(
                    fila,
                    (novo_custo, vizinho, caminho)
                )

    return float("inf"), []


# =========================================================
# GRAFO COM 50 NÓS
# FORMATO:
# nó: [(vizinho, distancia)]
# =========================================================

grafo = {

    1: [(8, 3), (9, 3), (14, 4)],

    2: [(9, 2), (7, 9), (6, 11), (4, 7)],

    3: [(8, 2), (12, 5), (10, 6)],

    4: [(6, 7), (7, 10), (5, 2), (2, 7), (9, 9)],

    5: [(4, 2), (6, 9)],

    6: [(4, 7), (5, 9), (2, 11), (9, 12), (11, 8)],

    7: [(4, 10), (2, 9), (11, 2)],

    8: [(1, 3), (3, 2), (9, 6), (12, 6), (14, 2)],

    9: [(1, 3), (2, 2), (4, 9), (6, 12), (8, 6)],

    10: [(3, 6), (11, 6), (12, 8), (14, 2)],

    11: [(6, 8), (7, 2), (10, 6), (13, 3)],

    12: [(3, 5), (8, 6), (10, 8)],

    13: [(10, 3), (11, 3), (14, 4)],

    14: [(1, 4), (8, 2), (10, 2), (13, 4), (29, 4)],

    15: [(23, 3), (24, 5), (26, 9), (29, 4)],

    16: [(24, 2), (26, 8)],

    17: [(18, 4), (24, 2),],

    18: [(17, 4), (19, 5), (24, 6), (26, 6)],

    19: [(18, 5), (26, 2)],

    20: [(21, 3), (23, 2), (27, 8)],

    21: [(20, 3), (22, 5), (23, 4), (25, 6), (27, 5)],

    22: [(21, 5), (23, 7), (25, 4), (27, 2)],

    23: [(15, 3), (20, 2), (21, 4), (22, 7), (24, 10), (28, 6), (29, 2)],

    24: [(15, 5), (16, 2), (17, 2), (18, 6), (23, 10), (26, 7)],

    25: [(21, 6), (22, 4), (26, 10), (27, 3), (29, 2)],

    26: [(15, 9), (16, 8), (19, 2), (18, 6), (24, 7), (25, 10)],

    27: [(20, 8), (21, 5), (22, 2), (25, 3)],

    28: [(23, 6)],

    29: [(15, 4), (23, 2), (25, 2), (14, 4), (50, 4)],

    30: [(40, 3), (41, 4), (47, 4), (50, 5)],

    31: [(41, 2), (42, 4)],

    32: [(33, 3), (42, 3)],

    33: [(32, 3), (42, 1)],

    34: [(41, 1), (45, 2)],

    35: [(45, 4)],

    36: [(44, 1), (45, 2), (47, 4)],

    37: [(43, 4), (46, 2)],

    38: [(40, 3), (49, 3)],

    39: [(40, 6), (46, 3)],

    40: [(30, 3), (38, 3), (39, 6), (41, 8), (46, 4), (50, 2), (49, 4)],

    41: [(30, 4), (31, 2), (34, 1), (40, 8), (42, 3), (47, 2)],

    42: [(31, 4), (32, 3), (33, 1), (41, 3), (48, 2)],

    43: [(37, 4), (44, 6), (46, 5), (50, 2)],

    44: [(36, 1), (43, 6), (45, 2), (47, 2)],

    45: [(34, 2), (35, 4), (36, 2), (44, 3), (48, 2)],

    46: [(37, 2), (39, 3), (40, 4), (43, 5)],

    47: [(30, 4), (36, 4), (41, 2), (44, 2)],

    48: [(42, 2), (45, 2)],

    49: [(38, 3), (40, 4)],

    50: [(30, 5), (40, 2), (43, 2), (29, 4)]
}


# =========================================================
# NOMES DOS LOCAIS
# =========================================================

locais = {

    1: "Riachuelo",
    2: "Americanas",
    3: "C&A",
    4: "Iskisita",
    5: "Pão de Açúcar",
    6: "Mc Donalds",
    7: "Miranda",
    8: "Corredor A1",
    9: "Corredor A2",
    10: "Corredor B1",
    11: "Corredor B2",
    12: "Entrada 1",
    13: "Entrada 2",
    14: "Elevador 1",
    15: "Riachuelo 2",
    16: "Centauro",
    17: "GameStation",
    18: "Praça de Alimentação",
    19: "Docelândia",
    20: "Drogaria Globo",
    21: "Marisa",
    22: "RiHappy",
    23: "Corredor C1",
    24: "Corredor C2",
    25: "Corredor D1",
    26: "Corredor D2",
    27: "Entrada 3",
    28: "Entrada 4",
    29: "Elevador 2",
    30: "Riachuelo 3",
    31: "Cinemark",
    32: "Teatro Riachuelo",
    33: "Outback",
    34: "Leitura",
    35: "Camarões",
    36: "Café São Braz",
    37: "Tábua de Carne",
    38: "Mangai",
    39: "Renner",
    40: "Corredor E1",
    41: "Corredor E2",
    42: "Corredor E3",
    43: "Corredor F1",
    44: "Corredor F2",
    45: "Corredor F3",
    46: "Corredor G1",
    47: "Corredor G2",
    48: "Corredor G3",
    49: "Entrada 5",
    50: "Elevador 3"
}


# =========================================================
# INTERFACE NO TERMINAL
# =========================================================

def ler_local(mensagem):
    while True:
        valor = input(mensagem).strip()
        if valor.isdigit() and int(valor) in locais:
            return int(valor)
        print("Número inválido. Escolha um local entre 1 e 50.")


def main():
    print("\n========== LOCAIS DISPONÍVEIS ==========\n")
    for numero, nome in locais.items():
        print(numero, "-", nome)

    origem = ler_local("\nDigite o número do local de ORIGEM: ")
    destino = ler_local("Digite o número do local de DESTINO: ")

    custo, caminho = dijkstra(grafo, origem, destino)

    print("\n========== RESULTADO ==========\n")
    if caminho:
        print("Melhor rota:\n")
        print(" → ".join(locais[no] for no in caminho))
        print("\nDistância total:", round(custo, 4))
    else:
        print("Não existe caminho.")


if __name__ == "__main__":
    main()
