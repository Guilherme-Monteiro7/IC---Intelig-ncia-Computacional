from ambiente import ProblemaAspirador
from busca import busca_arvore

def executar():
    problema = ProblemaAspirador()
    print(f"Estado Inicial: {problema.estado_inicial}")
    
    # Executa o algoritmo TREE-SEARCH
    solucao = busca_arvore(problema)
    
    if solucao:
        print(f"Solução encontrada com {len(solucao)} passos!")
        print("Passos:", " -> ".join(solucao))
    else:
        print("Não foi possível encontrar uma solução.")

if __name__ == "__main__":
    executar()