import numpy as np
import matplotlib.pyplot as plt
from minisom import MiniSom
from sklearn.datasets import load_wine
from sklearn.preprocessing import MinMaxScaler

print("Carregando o dataset Wine...")

# ATIVIDADE 3: Considerar outros datasets

data = load_wine()
X = data.data
y = data.target

# Normalização dos dados (Z-score ou MinMax são essenciais para o SOM)
scaler = MinMaxScaler()
X_normalized = scaler.fit_transform(X)

# ATIVIDADES 1 e 2: Variação de Topologias e Hiperparâmetros

print("Treinando as Redes SOM. Isso pode levar alguns segundos...")

configuracoes = [
    {"nome": "Cenário A (Padrão)", "grid": (10, 10), "sigma": 1.0, "eta": 0.5, "iteracoes": 1000},
    {"nome": "Cenário B (Underfitting)", "grid": (5, 5), "sigma": 0.5, "eta": 0.1, "iteracoes": 1000},
    {"nome": "Cenário C (Overfitting/Instável)", "grid": (20, 20), "sigma": 3.0, "eta": 0.8, "iteracoes": 1000}
]

plt.figure(figsize=(15, 5))

for i, config in enumerate(configuracoes):
    som = MiniSom(x=config["grid"][0], y=config["grid"][1], input_len=X.shape[1],
                  sigma=config["sigma"], learning_rate=config["eta"], random_seed=42)
    
    som.pca_weights_init(X_normalized)
    som.train_random(X_normalized, config["iteracoes"])
    
    # Plotando a U-Matrix
    plt.subplot(1, 3, i + 1)
    plt.pcolor(som.distance_map().T, cmap='bone_r')
    plt.colorbar(label='Distância para os vizinhos')
    
    # Adicionando os marcadores das classes do vinho
    markers = ['o', 's', 'D']
    colors = ['C0', 'C1', 'C2']
    for cnt, xx in enumerate(X_normalized):
        w = som.winner(xx)
        plt.plot(w[0] + 0.5, w[1] + 0.5, markers[y[cnt]], markerfacecolor='None',
                 markeredgecolor=colors[y[cnt]], markersize=8, markeredgewidth=2)
                 
    plt.title(f"{config['nome']}\nGrid: {config['grid']} | $\sigma$: {config['sigma']} | $\eta$: {config['eta']}")

plt.tight_layout()
print("Gerando gráficos...")
plt.show()