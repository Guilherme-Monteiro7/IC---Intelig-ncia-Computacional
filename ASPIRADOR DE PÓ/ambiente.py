class ProblemaAspirador:
    def __init__(self):
        # Estado Inicial: (Posição do Aspirador, Status A, Status B)
        # 'L' = Limpo, 'S' = Sujo
        self.estado_inicial = ('A', 'S', 'S') 

    def acoes(self, estado):
        posicao, status_a, status_b = estado
        return ['Esquerda', 'Direita', 'Aspirar']

    def resultado(self, estado, acao):
        posicao, status_a, status_b = estado
        
        if acao == 'Aspirar':
            if posicao == 'A': return ('A', 'L', status_b)
            else: return ('B', status_a, 'L')
        elif acao == 'Esquerda':
            return ('A', status_a, status_b)
        elif acao == 'Direita':
            return ('B', status_a, status_b)
        return estado

    def teste_objetivo(self, estado):
        # Objetivo: Ambos os quartos limpos ('L')
        return estado[1] == 'L' and estado[2] == 'L'