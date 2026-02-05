from collections import deque

def busca_arvore(problema):
    # Inicializa a fronteira usando o estado inicial (conforme PDF página 39)
    # Guardamos (estado_atual, caminho_ate_aqui)
    fronteira = deque([(problema.estado_inicial, [])])
    visitados = set() # Para evitar loops infinitos

    while fronteira:
        # Escolha um nó e remova-o da fronteira
        estado, caminho = fronteira.popleft()
        
        # Teste de objetivo
        if problema.teste_objetivo(estado):
            return caminho
        
        if estado not in visitados:
            visitados.add(estado)
            
            # Expanda o nó escolhido
            for acao in problema.acoes(estado):
                proximo_estado = problema.resultado(estado, acao)
                novo_caminho = caminho + [acao]
                fronteira.append((proximo_estado, novo_caminho))
                
    return None # Falha