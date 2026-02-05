import matplotlib.pyplot as plt

def plot_tsp_evolution(history):
    plt.figure(figsize=(10, 5))
    plt.plot(history)
    plt.title("Evolução da Distância no TSP")
    plt.xlabel("Geração")
    plt.ylabel("Distância Total (Menor é melhor)")
    plt.grid(True)
    plt.show()

def plot_route(rota, cidades):
    x = [cidades[i][0] for i in rota] + [cidades[rota[0]][0]]
    y = [cidades[i][1] for i in rota] + [cidades[rota[0]][1]]
    
    plt.figure(figsize=(8, 8))
    plt.plot(x, y, 'ro-')
    plt.title("Melhor Rota Encontrada")
    for i, txt in enumerate(rota):
        plt.annotate(txt, (cidades[i][0], cidades[i][1]))
    plt.show()