# Questão 9 — Dois registros da mesma contagem

> Processo de Poisson de taxa 6 por hora; $N(t)$ = total nos primeiros $t$ minutos.

## 1. O que a questão cobra

- Converter a taxa de unidade.
- Incrementos em intervalos disjuntos são independentes e Poisson.
- Valores **acumulados** ($N(10)$ e $N(30)$) não são independentes.
- Técnica central: reescrever eventos sobre acumulados em eventos sobre incrementos.

## 2. Teoria necessária

- $N(t) - N(s)\sim\text{Poisson}(\lambda(t-s))$, independente de tudo o que aconteceu em $[0,s]$.
- $\operatorname{Cov}(N(s),N(t)) = \lambda\min(s,t)$.
- Dado $N(t) = n$ e $s<t$: $N(s)\sim\text{Bin}(n, s/t)$.
- Para mostrar dependência: ache eventos $A$ e $B$ com $\mathbb{P}(A\cap B)\neq\mathbb{P}(A)\mathbb{P}(B)$.

## 3. Como montar o problema

**Passo 1 — linha do tempo.** Desenhe os instantes que aparecem e quebre em intervalos disjuntos:

```
0 ------ 10 ------------ 30 ----------------- 60   (minutos)
   I1          I2                 I3
```

**Passo 2 — tabela de incrementos.**

| Intervalo | duração | parâmetro $\lambda\cdot$duração | valor exigido |
|---|---|---|---|
| $I_1 = (0,10]$ | 10 | 1 | $N(10)$ |
| $I_2 = (10,30]$ | 20 | 2 | $N(30) - N(10)$ |

**Passo 3 — traduza.** "Marca 1 aos 10 e 3 aos 30" $\iff$ $I_1$ tem 1 e $I_2$ tem 2. Os acumulados viram incrementos por subtração.

**Passo 4 — multiplique** (independência dos incrementos).

**Matriz de covariância.** Para os acumulados $(N(t_1),\dots,N(t_k))$, a entrada $(i,j)$ é $\lambda\min(t_i,t_j)$. Monte a matriz preenchendo com o menor dos dois tempos.

## 4. Algoritmo para a prova

1. Converta a taxa para a unidade dos tempos.
2. Ordene os instantes e quebre em incrementos disjuntos.
3. Traduza cada valor acumulado exigido em valores de incrementos (diferenças sucessivas). Se alguma diferença for negativa, a probabilidade é 0.
4. Multiplique as probabilidades Poisson dos incrementos.
5. Para dependência entre acumulados: use eventos incompatíveis ou a covariância $\lambda\min(s,t)$.

## 5. Resolução comentada da questão original

**(a)** Taxa: $6/60 = 1/10$ por minuto. $N(10)\sim\text{Poisson}(1)$, $N(30)-N(10)\sim\text{Poisson}(2)$. Independentes porque contam chegadas em intervalos disjuntos $(0,10]$ e $(10,30]$.

**(b)** $\{N(10)=1, N(30)=3\} = \{N(10) = 1,\ N(30)-N(10) = 2\}$. Probabilidade: $e^{-1}\cdot e^{-2}\frac{2^2}{2!} = 2e^{-3}$.

**(c)** Não. $\{N(10)>0\}$ e $\{N(30) = 0\}$ têm probabilidades positivas, mas são incompatíveis ($N(30)\ge N(10)$). Logo $\mathbb{P}(\text{interseção}) = 0\neq\mathbb{P}(A)\mathbb{P}(B)$.

## 6. Armadilhas

- Usar taxa 6 com tempo em minutos.
- Calcular $\mathbb{P}(N(10)=1)\mathbb{P}(N(30)=3)$, como se acumulados fossem independentes.
- Esquecer que $N(30) - N(10)$ tem parâmetro $\lambda\cdot20$, não $\lambda\cdot30$.

---

## 7. Variações

### Variação fácil

Clientes chegam a uma loja segundo um Poisson de taxa 3 por hora. Tempo em minutos.

(a) Leis de $N(20)$ e de $N(60) - N(20)$.
(b) Calcule $\mathbb{P}(N(20) = 0,\ N(60) = 2)$.
(c) Calcule $\mathbb{P}(N(20) = 2,\ N(60) = 1)$ sem fazer contas longas.

### Variação média

Taxa 6 por hora, tempo em minutos.

(a) Calcule $\mathbb{P}(N(10) = 1,\ N(30) = 3,\ N(60) = 3)$.
(b) Calcule $\mathbb{P}(N(10) = 1\mid N(30) = 3)$.
(c) Interprete (b): dadas 3 chegadas em 30 minutos, cada uma está nos primeiros 10 minutos com que probabilidade?

### Variação difícil

Taxa 6 por hora, tempo em minutos.

(a) Monte a matriz de covariância do vetor $(N(10), N(30), N(60))$.
(b) Calcule a correlação entre $N(10)$ e $N(30)$.
(c) Calcule $\mathbb{E}[N(30)\mid N(10) = k]$ e $\mathbb{E}[N(10)\mid N(30) = n]$. Por que uma é "$k$ + constante" e a outra é "fração de $n$"?
(d) Usando a matriz de (a), calcule $\operatorname{Var}\big(N(60) - 2N(10)\big)$. (Use $\operatorname{Var}(a^\top X) = a^\top\Sigma a$.)

> Pense antes: para (d), $a = (-2, 0, 1)$. Confira o resultado escrevendo $N(60) - 2N(10)$ em incrementos independentes.

---

## 8. Resoluções das variações

### Fácil

**(a)** Taxa $3/60 = 1/20$ por minuto. $N(20)\sim\text{Poisson}(1)$, $N(60)-N(20)\sim\text{Poisson}(2)$.
**(b)** Incrementos: 0 e 2. $e^{-1}\cdot e^{-2}\frac{4}{2} = 2e^{-3}$.
**(c)** Zero: $N(60)\ge N(20)$ sempre, e o incremento exigido seria $-1$.

### Média

**(a)** Taxa $1/10$ por minuto. Incrementos exigidos: $(0,10]$: 1; $(10,30]$: 2; $(30,60]$: 0.

| Intervalo | parâmetro | valor | probabilidade |
|---|---|---|---|
| $(0,10]$ | 1 | 1 | $e^{-1}$ |
| $(10,30]$ | 2 | 2 | $2e^{-2}$ |
| $(30,60]$ | 3 | 0 | $e^{-3}$ |

Produto: $2e^{-6}$.

**(b)** $\frac{\mathbb{P}(N(10)=1, N(30)=3)}{\mathbb{P}(N(30)=3)} = \frac{2e^{-3}}{e^{-3}\,3^3/3!} = \frac{2}{27/6} = \frac{4}{9}$.

**(c)** $\text{Bin}(3, 1/3)$ em 1: $3\cdot\frac13\cdot\frac49 = \frac49$. Cada chegada cai nos primeiros 10 dos 30 minutos com probabilidade $10/30$, independentemente (os instantes, dado $N(30)=3$, são uniformes).

### Difícil

**(a)** $\lambda = 1/10$, $\Sigma_{ij} = \frac1{10}\min(t_i,t_j)$:

$$
\Sigma = \begin{pmatrix}1 & 1 & 1\\ 1 & 3 & 3\\ 1 & 3 & 6\end{pmatrix}.
$$

Regra para montar: na linha $i$, coluna $j$, coloque $\lambda$ vezes o menor dos dois tempos. A diagonal é a variância de cada um.

**(b)** $\rho = \frac{1}{\sqrt{1\cdot3}} = \frac1{\sqrt3}\approx0{,}577$.

**(c)** $N(30) = N(10) + [N(30)-N(10)]$, com o segundo termo independente de $N(10)$ e média 2: $\mathbb{E}[N(30)\mid N(10) = k] = k + 2$.
Na outra direção, dado $N(30) = n$, $N(10)\sim\text{Bin}(n,1/3)$: $\mathbb{E}[N(10)\mid N(30)=n] = n/3$.
Olhando para frente, o futuro é independente e se soma; olhando para trás, o total já fixado se reparte uniformemente.

**(d)** $a = (-2,0,1)$. $\Sigma a = (-2+0+1,\ -2+0+3,\ -2+0+6) = (-1, 1, 4)$. $a^\top\Sigma a = (-2)(-1) + 0 + 1\cdot4 = 6$.
Conferência: $N(60) - 2N(10) = -N(10) + [N(60) - N(10)]$, independentes com variâncias 1 e 5: total $1 + 5 = 6$.
