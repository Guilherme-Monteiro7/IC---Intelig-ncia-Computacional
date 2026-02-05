import numpy as np

def neuronio_mp(entradas, pesos, limiar):

    soma_ponderada = np.dot(entradas, pesos)

    return 1 if soma_ponderada >= limiar else 0

def testar_porta(nome, pesos, limiar):
    print(f"\n--- Porta Lógica: {nome} (θ={limiar}) ---")
    entradas = [[0, 0], [0, 1], [1, 0], [1, 1]]
    if nome == "NOT": entradas = [[0], [1]] 
    
    for e in entradas:
        res = neuronio_mp(e, pesos, limiar)
        print(f"Entrada: {e} -> Saída: {res}")


testar_porta("AND", pesos=[1, 1], limiar=2)


testar_porta("OR", pesos=[1, 1], limiar=1)

testar_porta("NOT", pesos=[-1], limiar=0)