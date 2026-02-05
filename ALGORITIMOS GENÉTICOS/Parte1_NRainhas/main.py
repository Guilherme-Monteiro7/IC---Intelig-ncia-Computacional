import random
from n_queens_ga import NQueensGA
from utils import plot_convergence, print_board

# --- PARÂMETROS CONFIGURÁVEIS ---
N = 8              # Número de rainhas
POPULACAO = 100    # Tamanho da população
MUTACAO = 0.1      # 10% de chance de mutação
CRUZAMENTO = 0.9   # 90% de chance de crossover
GERACOES = 1000    # Máximo de gerações
SEMENTES = [10, 42, 99] # Sementes para análise de estabilidade

def executar_testes():
    for seed in SEMENTES:
        random.seed(seed)
        print(f"Executando com Seed: {seed}")
        
        ga = NQueensGA(N, POPULACAO, MUTACAO, CRUZAMENTO)
        melhor_ind, gen_final = ga.solve(GERACOES)
        
        fitness_final = ga.get_fitness(melhor_ind)
        print(f"Finalizado na Geração: {gen_final}")
        print(f"Melhor Fitness: {fitness_final}/{ga.max_fitness}")
        
        if fitness_final == ga.max_fitness:
            print("Status: Solução Ótima Encontrada!")
        else:
            print("Status: Ótimo Local (Não convergiu)")
            
        print_board(melhor_ind)
        plot_convergence(ga.history, N, POPULACAO, MUTACAO)
        print("-" * 30)

if __name__ == "__main__":
    executar_testes()