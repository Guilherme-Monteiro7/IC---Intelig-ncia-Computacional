import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt
import warnings

# Ignorar avisos de 'fuzz' que podem poluir a saída
warnings.filterwarnings("ignore")

# 1. Definição das Variáveis e Universos
# Antecedentes (Entradas)
peso = ctrl.Antecedent(np.arange(40, 151, 1), 'peso')
altura = ctrl.Antecedent(np.arange(1.5, 2.01, 0.01), 'altura')

# Consequente (Saída)
imc = ctrl.Consequent(np.arange(15, 46, 1), 'imc', defuzzify_method='centroid')
# 2. Funções de Pertinência (Membership Functions)
# PESO
peso['leve']  = fuzz.trapmf(peso.universe,  [40, 40, 60, 75])
peso['medio'] = fuzz.trimf(peso.universe,   [70, 85, 100])
peso['alto']  = fuzz.trapmf(peso.universe,  [95, 110, 150, 150])

# ALTURA
altura['baixa'] = fuzz.trapmf(altura.universe, [1.5, 1.5, 1.6, 1.7])
altura['media'] = fuzz.trimf(altura.universe,  [1.65, 1.75, 1.85])
altura['alta']  = fuzz.trapmf(altura.universe, [1.8, 1.9, 2.0, 2.0])

# IMC (Classes de Saída)
imc['muito_magro'] = fuzz.trimf(imc.universe, [15, 16, 18.5])
imc['saudavel']    = fuzz.trimf(imc.universe, [18.5, 23, 25])
imc['sobrepeso']   = fuzz.trimf(imc.universe, [25, 28, 30])
imc['obeso']       = fuzz.trapmf(imc.universe, [29, 35, 45, 45])

# Visualização das variáveis (opcional, descomente para ver)
# peso.view()
# altura.view()
# imc.view()
# 3. Base de Regras
# Nota: Regras conflitantes podem gerar resultados inesperados (ex: regra 5 e 10)
regra1 = ctrl.Rule(peso['leve']  & altura['baixa'], imc['saudavel']) # Ajustado lógica (leve+baixo = normal)
regra2 = ctrl.Rule(peso['leve']  & altura['media'], imc['muito_magro'])
regra3 = ctrl.Rule(peso['leve']  & altura['alta'],  imc['muito_magro'])

regra4 = ctrl.Rule(peso['medio'] & altura['media'], imc['saudavel'])
regra5 = ctrl.Rule(peso['medio'] & altura['baixa'], imc['sobrepeso']) # Ajustado (médio+baixo = gordinho)
regra6 = ctrl.Rule(peso['medio'] & altura['alta'],  imc['saudavel'])

regra7 = ctrl.Rule(peso['alto'] & altura['baixa'], imc['obeso'])      # Ajustado
regra8 = ctrl.Rule(peso['alto'] & altura['media'], imc['sobrepeso'])
regra9 = ctrl.Rule(peso['alto'] & altura['alta'],  imc['saudavel'])   # Ajustado (alto+alto = distribui peso)

# Sistema de Controle
sistema_controle = ctrl.ControlSystem([
    regra1, regra2, regra3, regra4, regra5, 
    regra6, regra7, regra8, regra9
])
simulador_imc = ctrl.ControlSystemSimulation(sistema_controle)

# 4. Geração de Dados e Validação
# Gerar dados sintéticos
np.random.seed(42)
NUM_PONTOS = 50
dataset_peso   = np.clip(np.random.normal(80, 15, NUM_PONTOS), 40, 150)
dataset_altura = np.clip(np.random.normal(1.75, 0.1, NUM_PONTOS), 1.5, 2.0)

# IMC Clássico (Fórmula: Peso / Altura^2)
dataset_imc_classico = dataset_peso / (dataset_altura ** 2)

# IMC Fuzzy
dataset_imc_fuzzy = []
for p, a in zip(dataset_peso, dataset_altura):
    try:
        simulador_imc.input['peso'] = p
        simulador_imc.input['altura'] = a
        simulador_imc.compute()
        dataset_imc_fuzzy.append(simulador_imc.output['imc'])
    except:
        dataset_imc_fuzzy.append(np.nan) # Caso caia fora das regras

dataset_imc_fuzzy = np.array(dataset_imc_fuzzy)

# Remover NaNs para análise estatística
valid = ~np.isnan(dataset_imc_fuzzy)
imc_classico_valid = dataset_imc_classico[valid]
imc_fuzzy_valid    = dataset_imc_fuzzy[valid]

# 5. Análise de Resultados
# Correlação
correlacao = np.corrcoef(imc_classico_valid, imc_fuzzy_valid)[0, 1]

# Erro Absoluto
erro_absoluto = np.abs(imc_classico_valid - imc_fuzzy_valid)

print(f"--- RESULTADOS ESTATÍSTICOS ---")
print(f"Correlação Pearson: {correlacao:.4f}")
print(f"Erro Médio (MAE):   {erro_absoluto.mean():.4f}")
print(f"Erro Máximo:        {erro_absoluto.max():.4f}")

# Gráfico de Dispersão
plt.figure(figsize=(8, 6))
plt.scatter(imc_classico_valid, imc_fuzzy_valid, c='blue', alpha=0.6, label='Amostras')
plt.plot([15, 45], [15, 45], 'r--', label='Identidade (x=y)') # Linha ideal
plt.xlabel("IMC Clássico (Fórmula)")
plt.ylabel("IMC Fuzzy (Sistema Mamdani)")
plt.title("Comparação: Clássico vs Fuzzy")
plt.legend()
plt.grid(True, linestyle=':', alpha=0.6)
plt.show()

# 6. Teste Manual
def testar_manual(p, a):
    simulador_imc.input['peso'] = p
    simulador_imc.input['altura'] = a
    simulador_imc.compute()
    print(f"\nTeste Manual: {p}kg, {a}m")
    print(f"IMC Clássico: {p/(a**2):.2f}")
    print(f"IMC Fuzzy:    {simulador_imc.output['imc']:.2f}")
    
    # Visualizar onde cai o resultado nas funções de pertinência de saída
    imc.view(sim=simulador_imc)
    plt.show()

# Teste um caso
testar_manual(90, 1.75)