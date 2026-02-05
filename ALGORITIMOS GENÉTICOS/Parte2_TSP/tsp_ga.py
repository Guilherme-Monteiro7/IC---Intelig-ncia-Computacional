import random
import math

class TSPGA:
    def __init__(self, cidades, pop_size, mutation_rate, crossover_rate):
        self.cidades = cidades  # Lista de dicionários ou tuplas com (x, y)
        self.n = len(cidades)
        self.pop_size = pop_size
        self.mutation_rate = mutation_rate
        self.crossover_rate = crossover_rate
        self.history = []

    def calcular_distancia(self, c1_idx, c2_idx):
        c1 = self.cidades[c1_idx]
        c2 = self.cidades[c2_idx]
        return math.sqrt((c1[0] - c2[0])**2 + (c1[1] - c2[1])**2)

    def get_fitness(self, rota):
        distancia_total = 0
        for i in range(self.n):
            distancia_total += self.calcular_distancia(rota[i], rota[(i + 1) % self.n])
        # Fitness é o inverso da distância (queremos minimizar distância, então maximizamos o inverso)
        return 1 / distancia_total

    def create_individual(self):
        rota = list(range(self.n))
        random.shuffle(rota)
        return rota

    def selection_tournament(self, population, fitnesses, k=3):
        selected = random.sample(list(zip(population, fitnesses)), k)
        selected.sort(key=lambda x: x[1], reverse=True)
        return selected[0][0]

    def crossover_ox(self, p1, p2):
        """Order Crossover (OX): Preserva a ordem e evita duplicatas."""
        if random.random() < self.crossover_rate:
            start, end = sorted(random.sample(range(self.n), 2))
            
            filho = [None] * self.n
            filho[start:end+1] = p1[start:end+1]
            
            # Preenche o restante com os genes do p2 que não estão no filho
            p2_filtrado = [gene for gene in p2 if gene not in filho]
            
            idx_vazio = 0
            for i in range(self.n):
                if filho[i] is None:
                    filho[i] = p2_filtrado[idx_vazio]
                    idx_vazio += 1
            return filho
        return p1[:]

    def mutate_swap(self, rota):
        """Mutação por Troca: Troca duas cidades de lugar na rota."""
        if random.random() < self.mutation_rate:
            i, j = random.sample(range(self.n), 2)
            rota[i], rota[j] = rota[j], rota[i]
        return rota

    def solve(self, max_generations=500):
        population = [self.create_individual() for _ in range(self.pop_size)]
        
        for gen in range(max_generations):
            fitnesses = [self.get_fitness(ind) for ind in population]
            best_idx = fitnesses.index(max(fitnesses))
            melhor_distancia = 1 / fitnesses[best_idx]
            self.history.append(melhor_distancia)

            new_population = [population[best_idx]] # Elitismo

            while len(new_population) < self.pop_size:
                p1 = self.selection_tournament(population, fitnesses)
                p2 = self.selection_tournament(population, fitnesses)
                
                filho1 = self.crossover_ox(p1, p2)
                new_population.append(self.mutate_swap(filho1))
            
            population = new_population
            
        return population[0], self.history[-1]