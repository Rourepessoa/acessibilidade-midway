# ♿ Acessibilidade Midway — Grafos e caminhos mínimos

Projeto da disciplina **Matemática Computacional Aplicada** (Ciência da Computação — UnP).

A ideia: modelar os **três andares do Midway Mall** (Natal/RN) como um grafo e usar o **algoritmo de Dijkstra** para encontrar o trajeto mais curto entre lojas, entradas, corredores e elevadores — pensando em **pessoas com deficiência motora**, que precisam de rotas mais diretas e que passem pelos elevadores.

## Como funciona

| Elemento | No modelo |
|---|---|
| **Vértices (50)** | Lojas, entradas, corredores e elevadores, cada um com um número |
| **Arestas** | Conexões possíveis de deslocamento entre dois locais |
| **Pesos** | Distâncias entre os locais |
| **Entre andares** | Elevadores `14 ↔ 29 ↔ 50`, peso 4 em cada ligação |

O Dijkstra usa uma **fila de prioridade** (`heapq`):

1. **Seleciona** o vértice com menor custo acumulado;
2. **Compara** somando o peso de cada aresta ao custo atual e coloca as alternativas na fila;
3. **Finaliza** quando o destino sai da fila — esse é o custo mínimo.

## Mapas dos andares

**1º andar**
![1º andar](img/andar1.png)

**2º andar**
![2º andar](img/andar2.png)

**3º andar**
![3º andar](img/andar3.png)

## Exemplo

Entrada 1 (12) → Cinemark (31):

```
Entrada 1 → Corredor A1 → Elevador 1 → Elevador 2 → Elevador 3 → Riachuelo 3 → Corredor E2 → Cinemark
6 + 2 + 4 + 4 + 5 + 4 + 2 = 27
```

## Como executar

Requer apenas Python 3 (sem bibliotecas externas).

```bash
python midway_dijkstra.py
```

Escolha o número do local de origem e de destino na lista. Também dá para abrir o notebook `dijkstra_midway.ipynb` no Jupyter ou no Google Colab.

## Arquivos

- `midway_dijkstra.py` — script para rodar no terminal
- `dijkstra_midway.ipynb` — notebook original do trabalho
- `img/` — grafos de cada andar

## Próximos passos

- Voltar a incluir um peso de **acessibilidade** na função de custo (rampas, largura de corredor, piso), não só a distância.
- Interface visual mostrando a rota no mapa.

## Equipe

Rafael Kevyn • Vitor Hugo • Adalberto Pessoa • Heitor Vinicius
