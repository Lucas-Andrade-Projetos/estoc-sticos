"""Verificacao numerica das respostas das variacoes da Lista 3.

Uso: python3 verificacao.py
Usa apenas a biblioteca padrao. Cada linha imprime OK ou FALHA.
"""
from fractions import Fraction as F
from itertools import product
from math import exp, factorial, comb, sqrt, isclose, log

falhas = 0


def check(nome, obtido, esperado, tol=1e-9):
    global falhas
    ok = isclose(float(obtido), float(esperado), rel_tol=tol, abs_tol=tol)
    if not ok:
        falhas += 1
    print(f"{'OK   ' if ok else 'FALHA'} {nome}: obtido={float(obtido):.6f} esperado={float(esperado):.6f}")


def pois(k, mu):
    return exp(-mu) * mu**k / factorial(k)


def conv(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def iterar(f, n):
    q = F(0)
    for _ in range(n):
        q = f(q)
    return q


# Questao 1
p = [F(1, 3), F(2, 3)]
linha3 = conv(conv(p, p), p)
check("Q1 F linha 3, p32", linha3[2], F(12, 27))
col0 = [1, F(1, 3), F(1, 9), F(1, 27)]
check("Q1 M P(Z2=0|Z0=3)", sum(linha3[k] * col0[k] for k in range(4)), F(125, 729))
check("Q1 M P(Z2=3|Z0=3)", linha3[3] ** 2, F(64, 729))
lei = [F(1, 4), F(1, 2), F(1, 4)]
l2 = conv(lei, lei)
check("Q1 D P(Z2=2)", lei[1] * lei[2] + lei[2] * l2[2], F(7, 32))
check("Q1 D P(Z2=0)", lei[0] + lei[1] * lei[0] + lei[2] * l2[0], F(25, 64))

# Questao 2
check("Q2 F E Z3", 5 * 1.4**3, 13.72)
check("Q2 M n minimo", min(n for n in range(100) if 10 * (5 / 6) ** n < 1), 13)
m, s2 = F(2, 3), F(5, 9)
v1 = s2 * 6
v2 = m * m * v1 + s2 * 6 * m
check("Q2 D Var Z2", v2, F(100, 27))

# Questao 3
pg = lambda k: F(1, 4) * F(3, 4) ** k
check("Q3 D P(soma=2)", sum(pg(i) * pg(2 - i) for i in range(3)), F(27, 256))
check("Q3 M P(Pois6=2)", pois(2, 6), 18 * exp(-6))

# Questao 4
f4 = lambda s: F(1, 2) + s / 3 + s * s / 6
check("Q4 M q3", iterar(f4, 3), F(2833, 3456))
check("Q4 M P(T=2|Z0=2)", iterar(f4, 2) ** 2 - iterar(f4, 1) ** 2, F(145, 576))
f5 = lambda s: (F(1, 3) + F(2, 3) * s) ** 2
check("Q4 D q3", iterar(f5, 3), F(971, 2187) ** 2)
fF = lambda s: (1 + s + s * s) / 3
check("Q4 F q2", iterar(fF, 2), F(13, 27))

# Questao 5
qm = sqrt(5) - 2
check("Q5 M ponto fixo", ((1 + qm) / 2) ** 3, qm)
qd = (sqrt(3) - 1) / 2
check("Q5 D ponto fixo", 1 / 6 + qd / 2 + qd**3 / 3, qd)
check("Q5 D lim iteracao", float(iterar(lambda s: 1 / 6 + s / 2 + s**3 / 3, 2000)), qd, tol=1e-6)

# Questao 6
check("Q6 M k minimo", min(k for k in range(1, 20) if 1 - 0.25**k >= 0.99), 4)
check("Q6 D extincao", sum(pois(k, 2) * 0.25**k for k in range(60)), exp(-1.5))

# Questao 7
f7 = lambda s: F(1, 2) + s / 4 + s**3 / 4
check("Q7 D q2", iterar(f7, 2), F(21, 32))

# Questao 8
check("Q8 F exato", 0.995**200, 0.3669578217)
check("Q8 M aceitacao", 4 * exp(-3), 0.1991482735)
check("Q8 D reprovacao", 1 - 61 * exp(-6), 0.8487961172)

# Questao 9
check("Q9 M conjunta", pois(1, 1) * pois(2, 2) * pois(0, 3), 2 * exp(-6))
check("Q9 M condicional", pois(1, 1) * pois(2, 2) / pois(3, 3), 4 / 9)
S = [[1, 1, 1], [1, 3, 3], [1, 3, 6]]
a = [-2, 0, 1]
check("Q9 D a'Sa", sum(a[i] * S[i][j] * a[j] for i in range(3) for j in range(3)), 6)

# Questao 10
check("Q10 M P(1<T3<=2)", 5 * exp(-2) - 13 * exp(-4), sum(pois(k, 2) for k in range(3)) - sum(pois(k, 4) for k in range(3)))
check("Q10 D (b)", pois(0, 1) + pois(1, 1), 2 * exp(-1))

# Questao 11
check("Q11 M n=4", exp(-2) * 1.5**4, (pois(0, 0.5) + pois(1, 0.5)) ** 4)
check("Q11 D n por cota", min(n for n in range(1, 200) if 2 - n * (1 - exp(-2 / n)) <= 0.05), 40)
check("Q11 D n exato", min(n for n in range(1, 200) if 1 - exp(-2) * (1 + 2 / n) ** n <= 0.05), 38)


# Questao 12: distribuicao exata por enumeracao
def p_composto(k, mu, tamanhos):
    tot = 0.0
    for m in range(k + 1):
        w = 0.0
        for c in product(list(tamanhos), repeat=m):
            if sum(c) == k:
                pr = 1.0
                for x in c:
                    pr *= tamanhos[x]
                w += pr
        tot += pois(m, mu) * w
    return tot


T = {1: 0.75, 3: 0.25}
check("Q12 M S=3", p_composto(3, 2, T), 17 / 16 * exp(-2))
check("Q12 M S=4", p_composto(4, 2, T), 123 / 128 * exp(-2))
check("Q12 F S=2", p_composto(2, 1, {1: 0.5, 2: 0.5}), 5 / 8 * exp(-1))
# P(S par) via decomposicao S = N1 + 3 N3 (paridade de S = paridade de N1 + N3)
par = sum(pois(i, 1.5) * pois(j, 0.5) for i in range(60) for j in range(60) if (i + j) % 2 == 0)
check("Q12 D P(par) t=1/2", par, (1 + exp(-4)) / 2, tol=1e-6)

# Questao 13
check("Q13 original", pois(2, 3) * pois(4, 6), 243 * exp(-9))
check("Q13 M condicional", comb(6, 2) * (1 / 3) ** 2 * (2 / 3) ** 4, 80 / 243)
check("Q13 D filtro B", sum(pois(k, 9) for k in range(3)), 50.5 * exp(-9))

# Questao 14
check("Q14 D (b)", pois(3, 3) * (2 / 3) ** 3, 4 / 3 * exp(-3))
check("Q14 D E max", 1 / 12 + 1 / 6 - 1 / 18, 7 / 36)

# Questao 15
M = [[1, 0, 1], [0, 1, 1]]
D = [3, 1, 2]
Sig = [[sum(M[i][k] * D[k] * M[j][k] for k in range(3)) for j in range(2)] for i in range(2)]
check("Q15 D Var NA", Sig[0][0], 5)
check("Q15 D Cov", Sig[0][1], 2)
check("Q15 D Var soma", sum(sum(r) for r in Sig), 12)

print()
print("Todas as verificacoes passaram." if falhas == 0 else f"{falhas} verificacao(oes) falharam.")
