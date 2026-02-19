import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Perceptron, SGDClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
from matplotlib.colors import ListedColormap

# 1. Carregamento e Configuração Inicial
iris = load_iris()
X_full = iris.data
y = iris.target
class_names = iris.target_names

# Modelos a serem avaliados
# Nota: O SGDClassifier com loss='squared_error' minimiza o erro quadrático médio, 
# o que equivale matematicamente ao modelo ADALINE.
modelos = {
    "Perceptron": Perceptron(max_iter=1000, eta0=0.01, random_state=None),
    "ADALINE": SGDClassifier(loss='squared_error', max_iter=1000, eta0=0.001, learning_rate='constant', random_state=None),
    "MLP": MLPClassifier(hidden_layer_sizes=(10, 10), activation='relu', max_iter=2000, random_state=None)
}

# 2. Metodologia Experimental (10 Execuções Independentes com 4 atributos)
num_execucoes = 10
resultados = {nome: {'acc': [], 'cm': np.zeros((3, 3))} for nome in modelos.keys()}

print("Iniciando treinamento (10 execuções)...")
for i in range(num_execucoes):
    # Divisão 70% Treino / 30% Teste
    X_train, X_test, y_train, y_test = train_test_split(X_full, y, test_size=0.3, random_state=i)
    
    # Pré-processamento OBRIGATÓRIO: Padronização (Z-score)
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    for nome, modelo in modelos.items():
        modelo.fit(X_train_scaled, y_train)
        y_pred = modelo.predict(X_test_scaled)
        
        # Coletando métricas
        resultados[nome]['acc'].append(accuracy_score(y_test, y_pred))
        resultados[nome]['cm'] += confusion_matrix(y_test, y_pred)

# Exibindo Resultados Quantitativos
print("\n--- RESULTADOS QUANTITATIVOS ---")
for nome in modelos.keys():
    acc_media = np.mean(resultados[nome]['acc'])
    acc_std = np.std(resultados[nome]['acc'])
    cm_agregada = resultados[nome]['cm'] / num_execucoes # Matriz média
    
    print(f"\nModelo: {nome}")
    print(f"Acurácia Média: {acc_media:.4f} ± {acc_std:.4f}")
    print("Matriz de Confusão Média:\n", np.round(cm_agregada, 1))

# 3. Visualização das Fronteiras de Decisão (Apenas 2 atributos)
# Usaremos Comprimento da Pétala (índice 2) e Largura da Pétala (índice 3)
print("\nGerando gráficos de fronteira de decisão...")
X_vis = X_full[:, 2:4] 
X_train_v, X_test_v, y_train_v, y_test_v = train_test_split(X_vis, y, test_size=0.3, random_state=42)

scaler_v = StandardScaler()
X_train_v_scaled = scaler_v.fit_transform(X_train_v)
X_test_v_scaled = scaler_v.transform(X_test_v)

# Função auxiliar para plotar fronteiras
def plot_fronteira(X, y, modelo, titulo, ax):
    cmap_light = ListedColormap(['#FFAAAA', '#AAFFAA', '#AAAAFF'])
    cmap_bold = ListedColormap(['#FF0000', '#00FF00', '#0000FF'])
    
    x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
    y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
    xx, yy = np.meshgrid(np.arange(x_min, x_max, 0.02),
                         np.arange(y_min, y_max, 0.02))
    
    Z = modelo.predict(np.c_[xx.ravel(), yy.ravel()])
    Z = Z.reshape(xx.shape)
    
    ax.contourf(xx, yy, Z, cmap=cmap_light, alpha=0.8)
    ax.scatter(X[:, 0], X[:, 1], c=y, cmap=cmap_bold, edgecolor='k', s=20)
    ax.set_title(titulo)
    ax.set_xlabel('Comprimento da Pétala (Padronizado)')
    ax.set_ylabel('Largura da Pétala (Padronizado)')

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

for idx, (nome, modelo) in enumerate(modelos.items()):
    # Retreinar com apenas 2 atributos para visualização
    modelo.fit(X_train_v_scaled, y_train_v)
    plot_fronteira(X_test_v_scaled, y_test_v, modelo, f'Fronteira: {nome}', axes[idx])

plt.tight_layout()
plt.show()