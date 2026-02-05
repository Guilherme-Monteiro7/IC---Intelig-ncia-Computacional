import random
from tsp_ga import TSPGA
from utils_tsp import plot_tsp_evolution, plot_route

# Criando 20 cidades aleatórias em um plano 100x100
random.seed(42)
CIDADES = [(random.randint(0, 100), random.randint(0, 100)) for _ in range(20)]

# PARÂMETROS
POP_SIZE = 150
MUT_RATE = 0.05
CROSS_RATE = 0.9
GENERACOES = 500

if __name__ == "__main__":
    print("Iniciando GA para o Problema do Caixeiro Viajante...")
    
    ga = TSPGA(CIDADES, POP_SIZE, MUT_RATE, CROSS_RATE)
    melhor_rota, menor_distancia = ga.solve(GENERACOES)
    
    print(f"Melhor Rota encontrada: {melhor_rota}")
    print(f"Distância Total: {menor_distancia:.2f}")
    
    plot_tsp_evolution(ga.history)
    plot_route(melhor_rota, CIDADES)