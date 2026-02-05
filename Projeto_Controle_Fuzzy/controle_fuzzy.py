import numpy as np
import skfuzzy as fuzzy
from skfuzzy import control as ctrl

# 1. Definindo as variáveis do problema
servico = ctrl.Antecedent(np.arange(0, 11, 1), 'servico')
comida = ctrl.Antecedent(np.arange(0, 11, 1), 'comida')
gorjeta = ctrl.Consequent(np.arange(0, 26, 1), 'gorjeta')

# 2. Criando as funções de pertinência (Membership Functions)
servico.automf(3) # Cria automaticamente: poor, average, good
comida.automf(3)

gorjeta['baixa'] = fuzzy.trimf(gorjeta.universe, [0, 0, 13])
gorjeta['media'] = fuzzy.trimf(gorjeta.universe, [0, 13, 25])
gorjeta['alta'] = fuzzy.trimf(gorjeta.universe, [13, 25, 25])

# 3. Definindo as Regras Fuzzy
regra1 = ctrl.Rule(servico['poor'] | comida['poor'], gorjeta['baixa'])
regra2 = ctrl.Rule(servico['average'], gorjeta['media'])
regra3 = ctrl.Rule(servico['good'] | comida['good'], gorjeta['alta'])

# 4. Criando o Sistema de Controle
controle_sistema = ctrl.ControlSystem([regra1, regra2, regra3])
simulacao = ctrl.ControlSystemSimulation(controle_sistema)

# 5. Entrada de dados para teste
simulacao.input['servico'] = 9.5
simulacao.input['comida'] = 7.5

# Computando o resultado (Defuzzificação)
simulacao.compute()

print(f"Resultado da Gorjeta: {simulacao.output['gorjeta']:.2f}%")