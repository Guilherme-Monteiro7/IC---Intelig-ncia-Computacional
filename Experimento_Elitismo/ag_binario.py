import numpy as np
import matplotlib.pyplot as plt

# --- CONFIGURAÇÕES E FUNÇÃO OBJETIVO ---
TAM_CROMOSSOMO = 16
TAM_POPULACAO = 50
GERACOES = 100
TAXA_MUTACAO = 0.01
X_RANGE = [-10, 10]

def f(x):
    return 2*x**2 + 5*x

def decode(cromossomo):
    dec = int("".join(map(str, cromossomo)), 2)
    return X_RANGE[0] + (dec / (2**TAM_CROMOSSOMO - 1)) * (X_RANGE[1] - X_RANGE[0])

def calcular_hamming(pop):
    distancias = []
    for i in range(len(pop)):
        for j in range(i+1, len(pop)):
            distancias.append(np.sum(pop[i] != pop[j]))
    return np.mean(distancias)

# --- OPERADORES GENÉTICOS ---
def selecao_torneio(pop, fitness):
    indices = np.random.randint(0, len(pop), 3)
    return pop[indices[np.argmin(fitness[indices])]]

def crossover(p1, p2):
    ponto = np.random.randint(1, TAM_CROMOSSOMO-1)
    return np.concatenate([p1[:ponto], p2[ponto:]])

def mutar(ind, taxa):
    for i in range(len(ind)):
        if np.random.rand() < taxa:
            ind[i] = 1 - ind[i]
    return ind

# --- ENGINE DO AG ---
def executar_ag(elitismo_percent, restart_ativo=False):
    pop = np.random.randint(0, 2, (TAM_POPULACAO, TAM_CROMOSSOMO))
    n_elite = int(TAM_POPULACAO * elitismo_percent)
    
    stats = {'melhor': [], 'diversidade': []}
    
    for g in range(GERACOES):
        # Avaliação
        xs = np.array([decode(ind) for ind in pop])
        fitness = f(xs)
        
        stats['melhor'].append(np.min(fitness))
        stats['diversidade'].append(calcular_hamming(pop))
        
        # Mitigação: Reinicialização Parcial (Parte 4)
        if restart_ativo and stats['diversidade'][-1] < 1.0:
            pop[n_elite:] = np.random.randint(0, 2, (TAM_POPULACAO - n_elite, TAM_CROMOSSOMO))
        
        # Elitismo
        indices_elite = np.argsort(fitness)[:n_elite]
        elite = np.copy(pop[indices_elite])
        
        # Nova Geração
        nova_pop = []
        while len(nova_pop) < (TAM_POPULACAO - n_elite):
            p1, p2 = selecao_torneio(pop, fitness), selecao_torneio(pop, fitness)
            filho = crossover(p1, p2)
            nova_pop.append(mutar(filho, TAXA_MUTACAO))
        
        pop = np.vstack([elite, np.array(nova_pop)]) if n_elite > 0 else np.array(nova_pop)
        
    return stats

# --- EXECUÇÃO DOS EXPERIMENTOS ---
print("Executando experimentos... Aguarde.")
exp_a = [executar_ag(0.0) for _ in range(5)]
exp_b = [executar_ag(0.02) for _ in range(5)]
exp_c = [executar_ag(0.20) for _ in range(5)]
exp_c_mod = [executar_ag(0.20, restart_ativo=True) for _ in range(5)]

# Função para tirar média das 5 execuções
def media_stats(exps, chave):
    return np.mean([e[chave] for e in exps], axis=0)

# --- PLOTAGEM ---
plt.figure(figsize=(12, 5))

# Gráfico de Fitness
plt.subplot(1, 2, 1)
plt.plot(media_stats(exp_a, 'melhor'), label='A (0%)')
plt.plot(media_stats(exp_b, 'melhor'), label='B (2%)')
plt.plot(media_stats(exp_c, 'melhor'), label='C (20%)')
plt.title('Evolução do Melhor Fitness (Média 5 runs)')
plt.ylabel('Fitness (f(x))')
plt.legend()

# Gráfico de Diversidade
plt.subplot(1, 2, 2)
plt.plot(media_stats(exp_a, 'diversidade'), label='A (0%)')
plt.plot(media_stats(exp_b, 'diversidade'), label='B (2%)')
plt.plot(media_stats(exp_c, 'diversidade'), label='C (20%)')
plt.title('Diversidade Populacional (Dist. Hamming)')
plt.ylabel('Média Hamming')
plt.legend()

plt.tight_layout()
plt.show()