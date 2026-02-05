from collections import deque

def get_successors(k):
    """ Retorna os filhos de um nó k. """
    return [2 * k, 2 * k + 1]

def run_bfs(start, goal):
    """ Executa a Busca em Largura (BFS). """
    print(f"\n--- Executando BFS (Objetivo: {goal}) ---")
    
    # Fila (queue) para os nós a visitar
    queue = deque([(start, [start])]) # (nó, caminho_até_aqui)
    
    # Conjunto de visitados para evitar loops (embora esta árvore não tenha)
    visited = set()
    visited_order = []

    while queue:
        (current_node, path) = queue.popleft()
        
        visited_order.append(current_node)
        
        if current_node == goal:
            print(f"Objetivo {goal} encontrado!")
            print(f"Ordem de visita: {visited_order}")
            print(f"Caminho: {path}")
            return visited_order

        if current_node not in visited:
            visited.add(current_node)
            for successor in get_successors(current_node):
                # No problema, paramos em 15, mas a busca continuaria.
                # Vamos limitar artificialmente para o escopo do desenho.
                if successor <= 15: 
                    new_path = path + [successor]
                    queue.append((successor, new_path))
                    
    print(f"Objetivo {goal} não encontrado.")
    return visited_order

def run_dls(start, goal, limit):
    """ Executa a Busca em Profundidade Limitada (DLS) (recursiva). """
    print(f"\n--- Executando DLS (Objetivo: {goal}, Limite: {limit}) ---")
    
    visited_order = []

    def recursive_dls(current_node, path, depth):
        visited_order.append(current_node)
        
        # Teste de Objetivo
        if current_node == goal:
            return path, "found" # Solução encontrada
        
        # Teste de Limite de Profundidade
        if depth == limit:
            return None, "cutoff" # Limite atingido

        # Expansão
        cutoff_occurred = False
        for successor in get_successors(current_node):
            if successor <= 15: # Limite do problema
                new_path = path + [successor]
                result, status = recursive_dls(successor, new_path, depth + 1)
                
                if status == "found":
                    return result, "found"
                if status == "cutoff":
                    cutoff_occurred = True
        
        return None, "cutoff" if cutoff_occurred else "failure"

    # Inicia a busca
    result, status = recursive_dls(start, [start], 0)
    
    print(f"Ordem de visita: {visited_order}")
    if status == "found":
        print(f"Objetivo {goal} encontrado!")
        print(f"Caminho: {result}")
    else:
        print(f"Objetivo {goal} não encontrado (status: {status}).")

    return visited_order

# --- Exemplo de Execução ---
print("Resolvendo Exemplo 01.02...")

# b) BFS para o objetivo 11
run_bfs(start=1, goal=11)

# b) DLS para o objetivo 11 com limite 3
run_dls(start=1, goal=11, limit=3)