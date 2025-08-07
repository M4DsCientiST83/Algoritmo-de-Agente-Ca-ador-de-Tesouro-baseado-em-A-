# Agente Caçador de Tesouros

## Descrição

Este projeto implementa um agente inteligente que navega em um mapa 10x10 para encontrar um tesouro ('T') evitando poços ('P') e obstáculos ('X'). O agente utiliza algoritmos de busca e estratégias de exploração para mapear o ambiente desconhecido e encontrar o objetivo de forma eficiente.

## Como Funciona

### Mapa e Símbolos

O agente opera em um grid 10x10 onde:
- `T` = Tesouro (objetivo principal)
- `P` = Poço (perigoso, deve ser evitado)
- `X` = Obstáculo (intransponível)
- `+` = Indica proximidade do tesouro
- `-` = Indica proximidade de poços
- ` ` = Espaço livre
- `A` = Posição atual do agente
- `?` = Área ainda não explorada

### Algoritmos Utilizados

#### 1. Algoritmo A* (A-estrela)
- Usado para encontrar o caminho mais eficiente entre dois pontos
- Utiliza heurística de distância de Manhattan
- Evita obstáculos e poços conhecidos

#### 2. Estratégia de Exploração
O agente segue uma hierarquia de decisões:

1. **Busca por Alvo Direto**: Se conhece a localização do tesouro ('T') ou pistas ('+'), planeja um caminho direto
2. **Exploração Sistemática**: Identifica células seguras adjacentes a áreas conhecidas para expandir o mapeamento
3. **Movimento Aleatório Seguro**: Como último recurso, move-se aleatoriamente para células seguras não visitadas

#### 3. Sistema de Percepção
- A cada movimento, o agente percebe as células adjacentes
- Atualiza seu mapa interno com as informações descobertas
- Mantém registro de todas as posições já visitadas

### Estrutura do Código

#### Variáveis Globais
- `MAPA_REAL`: O mapa verdadeiro (conhecido apenas pelo sistema)
- `mapa_conhecido`: Mapa que o agente constrói durante a exploração
- `posicoes_visitadas`: Conjunto de coordenadas já exploradas

#### Funções Principais

**`perceber_vizinhanca(agente_pos)`**
- Revela o conteúdo das células adjacentes à posição atual
- Atualiza o mapa conhecido com as novas informações

**`encontrar_alvo()`**
- Busca por tesouros ('T') ou pistas ('+') no mapa conhecido
- Prioriza tesouros sobre pistas

**`encontrar_celulas_para_explorar()`**
- Identifica células desconhecidas adjacentes a áreas seguras conhecidas
- Retorna lista de coordenadas para exploração sistemática

**`a_estrela(inicio, fim)`**
- Implementa o algoritmo A* para pathfinding
- Retorna o caminho mais curto entre dois pontos
- Considera obstáculos e áreas perigosas

**`cacar_tesouro()`**
- Função principal que executa o loop do agente
- Controla a lógica de decisão e movimento
- Exibe o progresso e estatísticas

### Como Executar

```bash
python agente.py
```

### Saída do Programa

O programa exibe:
- Mapa atualizado a cada movimento
- Posição atual do agente
- Estratégia sendo utilizada (busca de alvo, exploração, etc.)
- Número de tics (movimentos) realizados
- Mensagem de sucesso ao encontrar o tesouro

### Exemplo de Execução

```
=== Agente Caçador de Tesouros ===
Objetivo: Encontrar o tesouro 'T' sem cair em poços ('P').
Símbolos: '+' = perto do tesouro, '-' = perto de poço

--- Tic 1 ---
Agente em (0, 0)
Nenhum indício visível. Explorando sistematicamente...

+---+---+---+---+---+---+---+---+---+---+
| ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
+---+---+---+---+---+---+---+---+---+---+
| ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
+---+---+---+---+---+---+---+---+---+---+
...
```

### Configuração

Para testar com diferentes mapas, descomente/modifique as definições alternativas de `MAPA_REAL` no código. Três mapas diferentes estão disponíveis como exemplos.