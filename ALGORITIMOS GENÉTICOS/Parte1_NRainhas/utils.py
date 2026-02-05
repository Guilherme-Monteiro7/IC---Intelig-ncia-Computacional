import matplotlib.pyplot as plt

def plot_convergence(history, n, pop_size, mut_rate):
    plt.figure(figsize=(10, 5))
    plt.plot(history, color='teal', linewidth=2)
    plt.title(f"Convergência N={n} | Pop={pop_size} | Mut={mut_rate}")
    plt.xlabel("Geração")
    plt.ylabel("Melhor Fitness (Pares s/ Conflito)")
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.show()

def print_board(solution):
    n = len(solution)
    print("\n--- Tabuleiro Resultante ---")
    for row in range(n):
        line = ""
        for col in range(n):
            if solution[col] == row:
                line += " Q "
            else:
                line += " . "
        print(line)
    print("----------------------------\n")