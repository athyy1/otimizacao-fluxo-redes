import numpy as np

# Definição da Matriz A (Coeficientes das variáveis x1 a x11)
# Linhas: Eq N1, Eq N2, Eq N3, Eq N4, Eq N5, Eq B1, Eq B2, Eq B3
A = np.array([
    [1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0],  # N1
    [0, 1, 1, 0, 0, 0, 1, -1, 0, 0, 0],  # N2
    [0, 0, 0, 1, 0, 0, 0, 0, -1, -1, 0], # N3
    [0, 0, 0, 0, 1, 0, 0, 1, 1, 0, -1],  # N4
    [0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1],   # N5
    [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],   # B1
    [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0],   # B2
    [0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0]    # B3
])

# Vetor b (Demandas e Ofertas)
b = np.array([25, 12, 8, 20, 15, 35, 30, 25])

# Resolução usando Mínimos Quadrados (Least Squares)
# rcond=None permite que o numpy defina o corte para valores singulares pequenos
x, residuals, rank, s = np.linalg.lstsq(A, b, rcond=None)

# Nomes das variáveis para facilitar a leitura
var_names = [
    "x1 (B1->N1)", "x2 (B1->N2)", "x3 (B2->N2)", "x4 (B2->N3)", 
    "x5 (B3->N4)", "x6 (B3->N5)", "x7 (N1->N2)", "x8 (N2->N4)", 
    "x9 (N3->N4)", "x10 (N3->N5)", "x11 (N4->N5)"
]

print("--- Resultados das Vazões (L/s) ---")
for name, value in zip(var_names, x):
    print(f"{name}: {value:.2f}")

print("\n--- Análise do Sistema ---")
print(f"Posto da Matriz (Rank): {rank}")
# Cálculo do erro residual (Se não for zero, o sistema é inconsistente)
erro = np.linalg.norm(np.dot(A, x) - b)
print(f"Erro residual da solução: {erro:.2f}")

# Verificação de Balanço Global
oferta_total = 35 + 30 + 25
demanda_total = 15 + 10 + 12 + 8 + 20 + 15
print(f"\nOferta Total: {oferta_total} L/s")
print(f"Demanda Total: {demanda_total} L/s")
print(f"Diferença: {oferta_total - demanda_total} L/s")
