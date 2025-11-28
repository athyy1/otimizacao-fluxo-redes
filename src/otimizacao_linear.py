import numpy as np
from scipy.optimize import linprog

# --- CONFIGURAÇÃO T5 (CORRIGIDA) ---

# Objetivo: Minimizar fluxo total
c = [1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0]

# Matrizes de conservação (iguais ao anterior)
A_eq = [
    [1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0],   # N1
    [0, 1, 1, 0, 0, 0, 1, -1, 0, 0, 0],   # N2
    [0, 0, 0, 1, 0, 0, 0, 0, -1, -1, 0],  # N3
    [0, 0, 0, 0, 1, 0, 0, 1, 1, 0, -1],   # N4
    [0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1]     # N5
]
b_eq = [25, 12, 8, 20, 15]

# Restrições das Bombas (Máximos)
A_ub = [
    [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0], # B1 <= 35
    [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0], # B2 <= 30
    [0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0]  # B3 <= 25
]
b_ub = [35, 30, 25]

# --- A MUDANÇA ESTÁ AQUI ---
# Aumentamos a capacidade dos tubos para 30 L/s para evitar o gargalo em N1
capacidade_max_cano = 30 
bounds = [(0, capacidade_max_cano) for _ in range(11)] 

res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')

print("--- Resultado T5 (Com tubos de 30 L/s) ---")
if res.success:
    print("Solução Ótima Encontrada!")
    print(f"Capacidade Máxima dos Tubos usada: {capacidade_max_cano} L/s")
    
    nomes = ["x1 (B1->N1)", "x2 (B1->N2)", "x3 (B2->N2)", "x4 (B2->N3)", 
             "x5 (B3->N4)", "x6 (B3->N5)", "x7 (N1->N2)", "x8 (N2->N4)", 
             "x9 (N3->N4)", "x10 (N3->N5)", "x11 (N4->N5)"]
    
    print("\n--- Vazões Otimizadas ---")
    for nome, valor in zip(nomes, res.x):
        # Destaca visualmente se o tubo está saturado (perto do limite)
        aviso = " [SATURADO]" if valor >= capacidade_max_cano - 0.1 else ""
        print(f"{nome}: {valor:.2f} L/s{aviso}")
        
    total_bombeado = sum(res.x[:6])
    print(f"\nTotal Bombeado: {total_bombeado:.2f} L/s")
    print(f"Demanda Total: 80.00 L/s")
    print(f"Eficiência: {100 * (80/total_bombeado):.1f}% da água bombeada é consumida.")
else:
    print("Ainda não foi possível resolver. Verifique as restrições.")
