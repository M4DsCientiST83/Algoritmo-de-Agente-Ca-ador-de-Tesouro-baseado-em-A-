import heapq
import time
import random

# ========================================
# MAPA 10x10 - (0,0) = canto inferior esquerdo
# ========================================
MAPA_REAL = [
    [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],  # linha 0
    ['-', '-', ' ', ' ', ' ', 'X', 'X', 'X', ' ', ' '],  # linha 1
    ['P', '-', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],  # linha 2
    ['-', '-', 'X', ' ', ' ', ' ', ' ', 'X', 'X', ' '],  # linha 3
    [' ', ' ', ' ', ' ', '+', '+', '+', ' ', ' ', ' '],  # linha 4
    ['-', '-', ' ', ' ', '+', 'T', '+', ' ', ' ', 'X'],  # linha 5
    ['P', '-', ' ', ' ', '+', '+', '+', ' ', ' ', ' '],  # linha 6
    ['-', '-', ' ', ' ', ' ', ' ', ' ', ' ', ' ', 'X'],  # linha 7
    [' ', ' ', ' ', ' ', ' ', ' ', ' ', '-', '-', '-'],  # linha 8
    [' ', ' ', ' ', ' ', ' ', ' ', ' ', '-', 'P', '-']   # linha 9
]

# MAPA_REAL = [
#     [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],  # linha 0
#     ['+', '+', 'X', ' ', ' ', 'X', 'X', 'X', ' ', ' '],  # linha 1
#     ['T', '+', 'X', ' ', ' ', ' ', ' ', ' ', ' ', ' '],  # linha 2
#     ['+', '+', 'X', ' ', ' ', ' ', ' ', 'X', 'X', ' '],  # linha 3
#     [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],  # linha 4
#     ['-', '-', ' ', ' ', ' ', 'X', ' ', ' ', ' ', 'X'],  # linha 5
#     ['P', '-', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],  # linha 6
#     ['-', '-', ' ', ' ', ' ', ' ', ' ', ' ', ' ', 'X'],  # linha 7
#     [' ', ' ', ' ', ' ', ' ', ' ', ' ', '-', '-', '-'],  # linha 8
#     [' ', ' ', ' ', ' ', ' ', ' ', ' ', '-', 'P', '-']   # linha 9
# ]

# MAPA_REAL = [
#     [' ', ' ', ' ', ' ', ' ', 'X', ' ', ' ', ' ', ' '],  # linha 0
#     [' ', ' ', ' ', ' ', ' ', 'X', 'X', 'X', ' ', ' '],  # linha 1
#     ['X', ' ', ' ', ' ', ' ', 'X', ' ', ' ', ' ', ' '],  # linha 2
#     [' ', ' ', ' ', ' ', '-', '-', 'X', ' ', 'X', 'X'],  # linha 3 
#     [' ', ' ', ' ', '-', 'P', 'X', ' ', ' ', ' ', ' '],  # linha 4
#     ['-', '-', ' ', 'X', '-', 'X', ' ', ' ', ' ', 'X'],  # linha 5
#     ['P', '-', ' ', 'X', ' ', 'X', ' ', ' ', ' ', ' '],  # linha 6
#     ['-', '-', ' ', 'X', ' ', 'X', ' ', ' ', ' ', 'X'],  # linha 7
#     [' ', ' ', ' ', ' ', ' ', ' ', ' ', '+', '+', '+'],  # linha 8
#     [' ', ' ', ' ', ' ', ' ', ' ', ' ', '+', 'T', '+']   # linha 9
# ]

ALTURA = 10
LARGURA = 10
POSICAO_INICIAL = (0, 0)

# Direções: cima, baixo, esquerda, direita
DIRECOES = [(-1, 0), (1, 0), (0, -1), (0, 1)]

# Mapa conhecido pelo agente
mapa_conhecido = [['?' for _ in range(LARGURA)] for _ in range(ALTURA)]

# Conjunto de posições já visitadas
posicoes_visitadas = set()

def eh_valida(pos):
    l, c = pos
    return 0 <= l < ALTURA and 0 <= c < LARGURA

# Heurística de Manhattan
def heuristica(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def perceber_vizinhanca(agente_pos):
    l, c = agente_pos
    for dl, dc in DIRECOES:
        nl, nc = l + dl, c + dc
        if eh_valida((nl, nc)) and mapa_conhecido[nl][nc] == '?':
            conteudo_real = MAPA_REAL[nl][nc]
            mapa_conhecido[nl][nc] = conteudo_real

def encontrar_alvo():
    # Prioridade: T > +
    for i in range(ALTURA):
        for j in range(LARGURA):
            if mapa_conhecido[i][j] == 'T':
                return (i, j)
    for i in range(ALTURA):
        for j in range(LARGURA):
            if mapa_conhecido[i][j] == '+' and (i, j) not in posicoes_visitadas:
                return (i, j)
    return None

def encontrar_celulas_para_explorar():
    """Encontra todas as células seguras e desconhecidas adjacentes a áreas conhecidas"""
    celulas = []
    for i in range(ALTURA):
        for j in range(LARGURA):
            # Se a célula é conhecida e segura
            if mapa_conhecido[i][j] not in ['?', 'P', 'X']:
                # Verifica vizinhos
                for dl, dc in DIRECOES:
                    ni, nj = i + dl, j + dc
                    if eh_valida((ni, nj)) and mapa_conhecido[ni][nj] == '?':
                        conteudo_real = MAPA_REAL[ni][nj]
                        if conteudo_real not in ['P', 'X'] and (ni, nj) not in celulas:
                            celulas.append((ni, nj))
    return celulas

def a_estrela(inicio, fim):
    if not eh_valida(fim):
        return None
    if mapa_conhecido[fim[0]][fim[1]] in ['P', 'X']:
        return None

    open_set = []
    heapq.heappush(open_set, (0, inicio))
    veio_de = {}
    g_score = {inicio: 0}
    f_score = {inicio: heuristica(inicio, fim)}

    while open_set:
        _, atual = heapq.heappop(open_set)

        if atual == fim:
            caminho = []
            while atual in veio_de:
                caminho.append(atual)
                atual = veio_de[atual]
            caminho.append(inicio)
            caminho.reverse()
            return caminho

        for dl, dc in DIRECOES:
            vizinho = (atual[0] + dl, atual[1] + dc)
            if not eh_valida(vizinho):
                continue
            celula = mapa_conhecido[vizinho[0]][vizinho[1]]
            if celula in ['P', 'X']:
                continue

            tentativo_g = g_score[atual] + 1
            if vizinho not in g_score or tentativo_g < g_score[vizinho]:
                veio_de[vizinho] = atual
                g_score[vizinho] = tentativo_g
                f_score[vizinho] = tentativo_g + heuristica(vizinho, fim)
                heapq.heappush(open_set, (f_score[vizinho], vizinho))

    return None

def imprimir_mapa():
    print("\n" + "+---" * LARGURA + "+")
    for linha in reversed(mapa_conhecido):
        print("|" + "|".join(f" {cel} " for cel in linha) + "|")
        print("+---" * LARGURA + "+")
    print()

def cacar_tesouro():
    print("=== Agente Caçador de Tesouros ===")
    print("Objetivo: Encontrar o tesouro 'T' sem cair em poços ('P').")
    print("Símbolos: '+' = perto do tesouro, '-' = perto de poço\n")

    global posicoes_visitadas
    posicao_agente = POSICAO_INICIAL
    tics = 0

    # Inicializa
    mapa_conhecido[posicao_agente[0]][posicao_agente[1]] = 'A'
    posicoes_visitadas.add(posicao_agente)

    while True:
        tics += 1
        print(f"\n--- Tic {tics} ---")
        print(f"Agente em ({posicao_agente[0]}, {posicao_agente[1]})")

        # Atualiza percepção
        perceber_vizinhanca(posicao_agente)

        # Verifica se encontrou o tesouro
        if MAPA_REAL[posicao_agente[0]][posicao_agente[1]] == 'T':
            print("🎉 Tesouro encontrado com sucesso!")
            imprimir_mapa()
            print(f"Concluído em {tics} tics.")
            return True

        proximo = None
        caminho_atual = []

        # 1. Busca alvo (T ou +)
        alvo = encontrar_alvo()
        if alvo and posicao_agente != alvo:
            print(f"Planejando caminho para alvo: {alvo}...")
            caminho_atual = a_estrela(posicao_agente, alvo)
            if caminho_atual and len(caminho_atual) > 1:
                proximo = caminho_atual[1]

        # 2. Se não achou alvo, explora sistematicamente
        if not proximo:
            print("Nenhum indício visível. Explorando sistematicamente...")
            
            # Encontra todas as células para explorar
            celulas_explorar = encontrar_celulas_para_explorar()
            
            # Remove células já visitadas
            celulas_explorar = [c for c in celulas_explorar if c not in posicoes_visitadas]
            
            if celulas_explorar:
                # Escolhe a mais próxima
                melhor_celula = None
                melhor_distancia = float('inf')
                
                for celula in celulas_explorar:
                    dist = heuristica(posicao_agente, celula)
                    if dist < melhor_distancia:
                        melhor_distancia = dist
                        melhor_celula = celula
                
                if melhor_celula:
                    print(f"Tentando alcançar célula para explorar: {melhor_celula}")
                    caminho_explorar = a_estrela(posicao_agente, melhor_celula)
                    if caminho_explorar and len(caminho_explorar) > 1:
                        proximo = caminho_explorar[1]
                        caminho_atual = caminho_explorar

        # 3. Se ainda não achou, tenta movimento aleatório seguro
        if not proximo:
            print("Explorando movimentos adjacentes...")
            movimentos_possiveis = []
            for dl, dc in DIRECOES:
                nl, nc = posicao_agente[0] + dl, posicao_agente[1] + dc
                if (eh_valida((nl, nc)) and 
                    (nl, nc) not in posicoes_visitadas and 
                    mapa_conhecido[nl][nc] not in ['P', 'X']):
                    movimentos_possiveis.append((nl, nc))
            
            if movimentos_possiveis:
                proximo = random.choice(movimentos_possiveis)

        if not proximo:
            print("⚠️ Sem movimento seguro disponível. Fim.")
            imprimir_mapa()
            return False

        # Atualiza posição
        mapa_conhecido[posicao_agente[0]][posicao_agente[1]] = MAPA_REAL[posicao_agente[0]][posicao_agente[1]]
        posicao_agente = proximo
        mapa_conhecido[posicao_agente[0]][posicao_agente[1]] = 'A'
        posicoes_visitadas.add(posicao_agente)

        imprimir_mapa()
        time.sleep(0.5)

if __name__ == "__main__":
    cacar_tesouro()