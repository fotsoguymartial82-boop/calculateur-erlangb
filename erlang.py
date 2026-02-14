import math

def erlang_b(A, N):
    numerator = (A ** N) / math.factorial(N)
    denominator = 0
    for k in range(N + 1):
        denominator += (A ** k) / math.factorial(k)
    return numerator / denominator


# 🔹 Projet 1 : Calcul du nombre de canaux N
def calculer_N(A, Pr):
    N = 1
    while erlang_b(A, N) > Pr:
        N += 1
    return N


# 🔹 Projet 2 : Calcul du trafic A
def calculer_A(N, Pr):
    A = 0.0
    step = 0.01
    while erlang_b(A, N) < Pr:
        A += step
    return round(A, 2)
