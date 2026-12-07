# Questão 12 — Volumes entregues em lotes

> Entregas: Poisson de taxa 4 por hora. Cada entrega traz 1 volume (prob. 3/4) ou 3 volumes (prob. 1/4), independentes. $S(t)$ = volumes em $t$ horas.

## 1. O que a questão cobra

- Escrever um processo de Poisson composto como soma aleatória.
- Fórmulas de média e variância de soma aleatória.
- Calcular probabilidades enumerando **composições** (quantas entregas e de que tamanhos).
- Distinguir composto de Poisson simples (tamanho dos saltos).

## 2. Teoria necessária

$S(t) = \sum_{i=1}^{M(t)}Y_i$, $M(t)\sim\text{Poisson}(\lambda t)$, $Y_i$ i.i.d. independentes de $M$.

$$
\mathbb{E}S(t) = \lambda t\,\mathbb{E}Y,\qquad\operatorname{Var}S(t) = \lambda t\,\mathbb{E}[Y^2],\qquad\mathbb{E}[s^{S(t)}] = e^{\lambda t(g_Y(s) - 1)}.
$$

Por que a variância usa $\mathbb{E}Y^2$: pela variância total, $\operatorname{Var}S = \mathbb{E}[M]\operatorname{Var}Y + \operatorname{Var}(M)(\mathbb{E}Y)^2 = \lambda t(\operatorname{Var}Y + (\mathbb{E}Y)^2) = \lambda t\,\mathbb{E}Y^2$.

**Decomposição** (quando $Y$ assume poucos valores): pelo afinamento, as entregas de tamanho $y$ formam Poisson($\lambda\,\mathbb{P}(Y=y)$), independentes entre si. Aqui: $S(t) = N_1(t) + 3N_3(t)$, $N_1\sim\text{Poisson}(3t)$, $N_3\sim\text{Poisson}(t)$, independentes.

## 3. Como montar o problema

Para $\mathbb{P}(S(t) = k)$, monte a **tabela de composições**: todas as formas de escrever $k$ como soma de tamanhos possíveis.

Exemplo, $k = 3$ com tamanhos $\{1,3\}$:

| Composição | nº de entregas $m$ | prob. de $M = m$ | prob. dos tamanhos |
|---|---|---|---|
| $1+1+1$ | 3 | $e^{-\mu}\mu^3/3!$ | $(3/4)^3$ |
| $3$ | 1 | $e^{-\mu}\mu$ | $1/4$ |

Atenção às **ordens**: se a composição tem tamanhos distintos (ex. $1+3$), multiplique pelo número de ordens ($1+3$ e $3+1$: fator 2). Ou, de forma mais limpa, use a decomposição $N_1 + 3N_3$, que elimina a contagem de ordens.

## 4. Algoritmo para a prova

1. Identifique $\lambda$, a lei de $Y$, e $\mu = \lambda t$.
2. $\mathbb{E}Y$ e $\mathbb{E}Y^2$. Média $\mu\mathbb{E}Y$, variância $\mu\mathbb{E}Y^2$.
3. Para $\mathbb{P}(S = k)$: tabela de composições, ou decomposição $\sum_y yN_y$ com $N_y\sim\text{Poisson}(\mu\,\mathbb{P}(Y=y))$ independentes.
4. Para comparar com Poisson simples: média vs. variância, ou tamanho dos saltos.

## 5. Resolução comentada da questão original

**(a)** $S(t) = \sum_{i=1}^{M(t)}Y_i$. $\mathbb{E}Y = \frac34 + \frac34 = \frac32$, $\mathbb{E}Y^2 = \frac34 + \frac94 = 3$. $\mathbb{E}S(t) = 4t\cdot\frac32 = 6t$, $\operatorname{Var}S(t) = 4t\cdot3 = 12t$.

**(b)** Dois volumes só com duas entregas de 1 volume (não há entrega de 2). $M(1/2)\sim\text{Poisson}(2)$: $e^{-2}\frac{4}{2}\left(\frac34\right)^2 = \frac{9}{8}e^{-2}$.

**(c)** O composto tem saltos de tamanho 3; o Poisson simples só tem saltos de tamanho 1. (Também: no composto a variância $12t$ difere da média $6t$.)

## 6. Armadilhas

- $\operatorname{Var}S = \lambda t\operatorname{Var}Y$. Errado: é $\mathbb{E}Y^2$.
- Esquecer o fator de ordens em composições com tamanhos distintos.
- Tratar "dois volumes" como "duas entregas".

---

## 7. Variações

### Variação fácil

Clientes chegam a uma padaria segundo Poisson de taxa 3 por hora; cada um compra 1 ou 2 pães com probabilidade $1/2$ cada.

(a) Média e variância do número de pães vendidos em $t$ horas.
(b) Probabilidade de vender exatamente 1 pão em 20 minutos.
(c) Probabilidade de vender exatamente 2 pães em 20 minutos.

### Variação média

Modelo da questão original (taxa 4, tamanhos 1 ou 3 com 3/4 e 1/4), meia hora.

(a) Monte a tabela de composições e calcule $\mathbb{P}(S(1/2) = 3)$.
(b) Monte a tabela de composições e calcule $\mathbb{P}(S(1/2) = 4)$. Cuidado com as ordens.
(c) Refaça (b) usando $S = N_1 + 3N_3$.

### Variação difícil

Modelo da questão original.

(a) Escreva a geradora $\mathbb{E}[s^{S(t)}]$.
(b) Usando $s = -1$, calcule $\mathbb{P}(S(t)\text{ par})$.
(c) Explique o resultado de (b) sem geradora, pensando na paridade dos tamanhos.
(d) Use a decomposição $S = N_1 + 3N_3$ para recalcular $\operatorname{Var}S(t)$ e $\operatorname{Cov}(S(t), M(t))$.

> Pense antes: $\mathbb{E}[(-1)^S] = \mathbb{P}(S\text{ par}) - \mathbb{P}(S\text{ ímpar})$.

---

## 8. Resoluções das variações

### Fácil

**(a)** $\mathbb{E}Y = 3/2$, $\mathbb{E}Y^2 = (1+4)/2 = 5/2$. Média $3t\cdot\frac32 = 4{,}5t$; variância $3t\cdot\frac52 = 7{,}5t$.
**(b)** $\mu = 1$. Um pão: uma única compra de 1 pão. $e^{-1}\cdot\frac12$.
**(c)** Composições: $2$ (uma compra de 2) ou $1+1$ (duas compras de 1).
$e^{-1}\cdot1\cdot\frac12 + e^{-1}\frac{1}{2}\cdot\frac14 = e^{-1}\left(\frac12+\frac18\right) = \frac58e^{-1}$.

### Média

$\mu = 2$.

**(a)**

| Composição | $m$ | $\mathbb{P}(M=m)$ | tamanhos | ordens | contribuição |
|---|---|---|---|---|---|
| $1+1+1$ | 3 | $e^{-2}\frac{8}{6}$ | $(3/4)^3$ | 1 | $e^{-2}\frac{9}{16}$ |
| $3$ | 1 | $2e^{-2}$ | $1/4$ | 1 | $e^{-2}\frac{1}{2}$ |

Total: $e^{-2}\left(\frac{9}{16}+\frac{8}{16}\right) = \frac{17}{16}e^{-2}$.

**(b)**

| Composição | $m$ | $\mathbb{P}(M=m)$ | tamanhos | ordens | contribuição |
|---|---|---|---|---|---|
| $1+1+1+1$ | 4 | $e^{-2}\frac{16}{24}$ | $(3/4)^4$ | 1 | $e^{-2}\frac{27}{128}$ |
| $1+3$ | 2 | $e^{-2}\cdot2$ | $\frac34\cdot\frac14$ | 2 | $e^{-2}\cdot\frac{3}{4}$ |

Total: $e^{-2}\left(\frac{27}{128}+\frac{96}{128}\right) = \frac{123}{128}e^{-2}$.

**(c)** $N_1\sim\text{Poisson}(3/2)$, $N_3\sim\text{Poisson}(1/2)$. $S = 4$: $(N_1,N_3) = (4,0)$ ou $(1,1)$.
$e^{-3/2}\frac{(3/2)^4}{24}\cdot e^{-1/2} + e^{-3/2}\frac32\cdot e^{-1/2}\frac12 = e^{-2}\left(\frac{81}{384} + \frac34\right) = e^{-2}\left(\frac{27}{128} + \frac{96}{128}\right) = \frac{123}{128}e^{-2}$. Sem contar ordens.

### Difícil

**(a)** $g_Y(s) = \frac34s + \frac14s^3$. $\mathbb{E}[s^{S(t)}] = \exp\left(4t\left(\frac34s + \frac14s^3 - 1\right)\right)$.
**(b)** $g_Y(-1) = -\frac34 - \frac14 = -1$. $\mathbb{E}[(-1)^S] = e^{4t(-2)} = e^{-8t}$. Como $\mathbb{P}(\text{par}) + \mathbb{P}(\text{ímpar}) = 1$: $\mathbb{P}(S\text{ par}) = \frac{1 + e^{-8t}}{2}$.
**(c)** Todo tamanho (1 ou 3) é ímpar, então $S$ é par $\iff$ $M$ é par. Para $M\sim\text{Poisson}(4t)$, $\mathbb{P}(M\text{ par}) = \frac{1 + e^{-8t}}{2}$.
**(d)** $\operatorname{Var}S = \operatorname{Var}N_1 + 9\operatorname{Var}N_3 = 3t + 9t = 12t$.
$M = N_1 + N_3$. $\operatorname{Cov}(S, M) = \operatorname{Cov}(N_1 + 3N_3,\ N_1+N_3) = \operatorname{Var}N_1 + 3\operatorname{Var}N_3 = 3t + 3t = 6t$. (Confere com a fórmula geral $\lambda t\,\mathbb{E}Y = 6t$.)
