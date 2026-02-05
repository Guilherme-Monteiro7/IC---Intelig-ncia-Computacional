import random
import matplotlib.pyplot as plt

class NQueensGA:
    def __init__(self, n, pop_size, mutation_rate, crossover_rate):
        self.n = n
        self.pop_size = pop_size
        self.mutation_rate = mutation_rate
        self.crossover_rate = crossover_rate
        self.max_fitness = (n * (n - 1)) // 2  # Total de pares de rainhas
        self.history = [] # Para o relatório: guarda o melhor fitness por geração

    def create_individual(self):
        """Representação: Cada índice é uma coluna, valor é a linha."""
        return [random.randint(0, self.n - 1) for _ in range(self.n)]

    def get_fitness(self, individual):
        """Calcula pares de rainhas que NÃO se atacam."""
        conflitos = 0
        for i in range(self.n):
            for j in range(i + 1, self.n):
                # Conflito de Linha
                if individual[i] == individual[j]:
                    conflitos += 1
                # Conflito de Diagonal
                elif abs(individual[i] - individual[j]) == abs(i - j):
                    conflitos += 1
        return self.max_fitness - conflitos

    def selection_tournament(self, population, fitnesses, k=3):
        """Seleção por Torneio: pega K aleatórios e escolhe o melhor."""
        selected = random.sample(list(zip(population, fitnesses)), k)
        selected.sort(key=lambda x: x[1], reverse=True)
        return selected[0][0]

    def crossover(self, parent1, parent2):
        """Cruzamento de Ponto Único."""
        if random.random() < self.crossover_rate:
            point = random.randint(1, self.n - 1)
            child1 = parent1[:point] + parent2[point:]
            child2 = parent2[:point] + parent1[point:]
            return child1, child2
        return parent1[:], parent2[:]

    def mutate(self, individual):
        """Mutação: Altera a linha de uma rainha em uma coluna aleatória."""
        if random.random() < self.mutation_rate:
            index = random.randint(0, self.n - 1)
            individual[index] = random.randint(0, self.n - 1)
        return individual

    def solve(self, max_generations=1000):
        # 1. População Inicial
        population = [self.create_individual() for _ in range(self.pop_size)]
        
        for gen in range(max_generations):
            fitnesses = [self.get_fitness(ind) for ind in population]
            best_fitness = max(fitnesses)
            self.history.append(best_fitness)

            # Se achamos a solução perfeita
            if best_fitness == self.max_fitness:
                print(f"Solução encontrada na geração {gen}!")
                return population[fitnesses.index(best_fitness)], gen

            new_population = []
            # Mantém o melhor (Elitismo simples)
            new_population.append(population[fitnesses.index(best_fitness)])

            while len(new_population) < self.pop_size:
                p1 = self.selection_tournament(population, fitnesses)
                p2 = self.selection_tournament(population, fitnesses)
                
                c1, c2 = self.crossover(p1, p2)
                new_population.append(self.mutate(c1))
                if len(new_population) < self.pop_size:
                    new_population.append(self.mutate(c2))
            
            population = new_population
        
        return population[fitnesses.index(max(fitnesses))], max_generations

def plot_convergence(history):
    plt.plot(history)
    plt.title("Convergência do Algoritmo Genético")
    plt.xlabel("Geração")
    plt.ylabel("Melhor Fitness (Pares não conflitantes)")
    plt.grid(True)
    plt.show()

# --- EXECUÇÃO ---
if __name__ == "__main__":
    N = 8  # Tamanho do tabuleiro (N-Rainhas)
    POP = 100
    MUT_RATE = 0.1
    CROSS_RATE = 0.8
    
    ga = NQueensGA(N, POP, MUT_RATE, CROSS_RATE)
    best_solution, generation = ga.solve(max_generations=500)
    
    print(f"Melhor Indivíduo: {best_solution}")
    print(f"Fitness: {ga.get_fitness(best_solution)} / {ga.max_fitness}")
    
    plot_convergence(ga.history) 