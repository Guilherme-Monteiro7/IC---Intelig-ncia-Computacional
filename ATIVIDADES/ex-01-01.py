import heapq
romania_map = {
    'Arad': {'Zerind': 75, 'Sibiu': 140, 'Timisoara': 118},
    'Zerind': {'Arad': 75, 'Oradea': 71},
    'Oradea': {'Zerind': 71, 'Sibiu': 151},
    'Sibiu': {'Arad': 140, 'Oradea': 151, 'Fagaras': 99, 'Rimnicu Vilcea': 80},
    'Timisoara': {'Arad': 118, 'Lugoj': 111},
    'Lugoj': {'Timisoara': 111, 'Mehadia': 70},
    'Mehadia': {'Lugoj': 70, 'Drobeta': 75},
    'Drobeta': {'Mehadia': 75, 'Craiova': 120},
    'Craiova': {'Drobeta': 120, 'Rimnicu Vilcea': 146, 'Pitesti': 138},
    'Rimnicu Vilcea': {'Sibiu': 80, 'Craiova': 146, 'Pitesti': 97},
    'Fagaras': {'Sibiu': 99, 'Bucharest': 211},
    'Pitesti': {'Rimnicu Vilcea': 97, 'Craiova': 138, 'Bucharest': 101},
    'Bucharest': {'Fagaras': 211, 'Pitesti': 101, 'Giurgiu': 90, 'Urziceni': 85},
    'Giurgiu': {'Bucharest': 90},
    'Urziceni': {'Bucharest': 85, 'Hirsova': 98, 'Vaslui': 142},
    'Hirsova': {'Urziceni': 98, 'Eforie': 86},
    'Eforie': {'Hirsova': 86},
    'Vaslui': {'Urziceni': 142, 'Iasi': 92},
    'Iasi': {'Vaslui': 92, 'Neamt': 87},
    'Neamt': {'Iasi': 87}
}

def get_road_cost(city1, city2):
    """ Retorna o custo da estrada entre duas cidades. """
    if city1 == city2:
        return 0  # Esperar na mesma cidade tem custo 0
    if city1 in romania_map and city2 in romania_map[city1]:
        return romania_map[city1][city2]
    return float('inf') # Movimento impossível

def solve_friends_problem(start_c1, start_c2):
    """ Encontra o caminho de menor custo para os amigos se encontrarem usando UCS. """
    
    # Estado inicial (amigo1, amigo2)
    start_state = (start_c1, start_c2)
    
    # Fila de prioridade: (custo_total, estado_atual, caminho_percorrido)
    pq = [(0, start_state, [start_state])]
    
    # Conjunto de estados já visitados para evitar loops
    visited = set()

    while pq:
        # Pega o estado com o menor custo da fila
        (cost, state, path) = heapq.heappop(pq)
        
        c1, c2 = state

        # 1. Teste de Objetivo
        if c1 == c2:
            print(f"--- Solução Encontrada! ---")
            print(f"Custo total: {cost}")
            print("Caminho (estados (A1, A2)):")
            for p in path:
                print(f"  {p}")
            return cost, path

        # 2. Evitar ciclos
        if state in visited:
            continue
        visited.add(state)

        # 3. Função Sucessora (Gerar todas as ações possíveis)
        
        # Ações possíveis para Amigo 1 (inclui "esperar")
        moves_c1 = list(romania_map[c1].keys()) + [c1] 
        # Ações possíveis para Amigo 2 (inclui "esperar")
        moves_c2 = list(romania_map[c2].keys()) + [c2]

        # Gerar todos os pares de movimentos
        for next_c1 in moves_c1:
            for next_c2 in moves_c2:
                
                # Ignorar se for o mesmo estado (ambos esperam e não é objetivo)
                if (next_c1, next_c2) == state:
                    continue
                
                # Calcular o custo da ação (formulação do problema)
                action_cost = max(
                    get_road_cost(c1, next_c1), 
                    get_road_cost(c2, next_c2)
                )

                if action_cost == float('inf'):
                    continue # Movimento inválido

                new_cost = cost + action_cost
                new_state = (next_c1, next_c2)
                new_path = path + [new_state]
                
                heapq.heappush(pq, (new_cost, new_state, new_path))

    print("Nenhuma solução encontrada.")
    return None, None

# --- Exemplo de Execução ---
print("Resolvendo Exemplo 01.01...")
# Onde os amigos se encontram mais rápido se um começar em Arad e outro em Bucharest?
solve_friends_problem('Arad', 'Bucharest')

print("\nResolvendo um exemplo mais simples...")
# Onde se encontram se um começar em Arad e outro em Sibiu?
solve_friends_problem('Arad', 'Sibiu')