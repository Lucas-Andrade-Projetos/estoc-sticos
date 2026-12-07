# Questão 3 — Lendo uma função geradora

> $f(s) = \dfrac{2 + 3s + s^3}{6}$.

## 1. O que a questão cobra

- Ler a lei de $\xi$ a partir dos coeficientes de $f$.
- Interpretar $f(0)$, $f(1)$, $f'(1)$.
- Usar $f(s)^k$ para obter a lei de $Z_{n+1}$ dado $Z_n = k$.

## 2. Teoria necessária

$$
f(s) = \sum_k p_k s^k \quad\Longrightarrow\quad p_k = \text{coeficiente de } s^k = \frac{f^{(k)}(0)}{k!}.
$$

- $f(0) = p_0$, $f(1) = 1$, $f'(1) = m$.
- Se $X, Y$ independentes: $G_{X+Y}(s) = G_X(s)G_Y(s)$. Logo, dado $Z_n = k$, a geradora de $Z_{n+1}$ é $f(s)^k$.
- Geradoras úteis para reconhecer:
  - Bernoulli$(p)$: $1-p+ps$.
  - Binomial$(n,p)$: $(1-p+ps)^n$.
  - Poisson$(\lambda)$: $e^{\lambda(s-1)}$.
  - Geométrica em $\{0,1,\dots\}$, $p_k = (1-r)r^k$: $\dfrac{1-r}{1-rs}$.

## 3. Como montar o problema

1. **Separe** a fração termo a termo: $f(s) = \frac{2}{6} + \frac{3}{6}s + \frac{1}{6}s^3$.
2. **Leia** cada coeficiente como uma probabilidade: o expoente é o número de filhos.
3. **Coeficiente ausente** (aqui, $s^2$) significa probabilidade zero.
4. Para $Z_n = k$: **expanda** $f(s)^k$ só até o grau que precisa.

## 4. Algoritmo para a prova

1. Coloque $f$ na forma $\sum p_k s^k$ (se for fechada, reconheça a lei ou use série).
2. Confira $f(1) = 1$.
3. $m = f'(1)$. Se precisar de variância: $\sigma^2 = f''(1) + f'(1) - f'(1)^2$.
4. Dado $Z_n = k$: geradora $f(s)^k$. Para o coeficiente de $s^j$, liste as formas de escrever $j$ como soma de $k$ números de filhos possíveis, ou expanda.
5. Para extinção (adiantando Q4 e Q5): $q_1 = f(0)$; $q$ = menor raiz de $f(s) = s$.

## 5. Resolução comentada da questão original

**(a)** $p_0 = 1/3$, $p_1 = 1/2$, $p_3 = 1/6$, demais zero. $\mathbb{P}(\xi\le1) = \frac13+\frac12 = \frac56$.

**(b)** $f(0) = 1/3$: probabilidade de nenhum filho. $f(1) = (2+3+1)/6 = 1$: as probabilidades somam 1. $f'(s) = (3+3s^2)/6$, $f'(1) = 1$: média de um filho (caso crítico).

**(c)** $f(s)^2 = \left(\frac13 + \frac12 s + \frac16 s^3\right)^2$.
- Coeficiente de $s$: só $s^0\cdot s^1$ e $s^1\cdot s^0$: $2\cdot\frac13\cdot\frac12 = \frac13$.
- Coeficiente de $s^2$: só $s^1\cdot s^1$ (não há $s^2$ em $f$, e $s^0\cdot s^2$ não existe): $\frac14$.

## 6. Armadilhas

- Esquecer o fator 2 nos termos cruzados de $f(s)^2$.
- Supor que existe $p_2$ só porque existe $p_3$.
- Confundir $f'(1)$ (média) com $f'(0)$ ($= p_1$).

---

## 7. Variações

### Variação fácil

$f(s) = \dfrac{1 + 2s + 3s^2 + 2s^4}{8}$.

(a) Leia a lei de $\xi$ e confira que é uma lei de probabilidade.
(b) Calcule $f(0)$, $f'(1)$ e $\mathbb{P}(\xi\ge 2)$.
(c) Dado $Z_n = 2$, calcule $\mathbb{P}(Z_{n+1} = 0)$ e $\mathbb{P}(Z_{n+1}=1)$.

### Variação média

$f(s) = e^{2(s-1)}$.

(a) Que lei é essa? Calcule $p_0$, $p_1$, $p_2$ derivando $f$ em $s=0$.
(b) Calcule $m$.
(c) Dado $Z_n = 3$, identifique a lei de $Z_{n+1}$ **sem expandir nada** e calcule $\mathbb{P}(Z_{n+1} = 2\mid Z_n = 3)$.

> Pense antes: o que é $\left(e^{2(s-1)}\right)^3$?

### Variação difícil

$f(s) = \dfrac{1/4}{1 - \frac34 s}$.

(a) Expanda $f$ em série de potências e escreva $p_k$. Que lei é essa?
(b) Calcule $m$ derivando $f$.
(c) Dado $Z_n = 2$, escreva $f(s)^2$, expanda em série e obtenha $\mathbb{P}(Z_{n+1} = 0)$ e $\mathbb{P}(Z_{n+1} = 2)$. Confira $\mathbb{P}(Z_{n+1}=2)$ diretamente, somando os casos.
(d) Calcule a probabilidade de extinção a partir de um indivíduo.

> Pense antes: $\frac{1}{(1-x)^2} = \sum_{k\ge0}(k+1)x^k$.

---

## 8. Resoluções das variações

### Fácil

**(a)** $p_0 = 1/8$, $p_1 = 2/8$, $p_2 = 3/8$, $p_4 = 2/8$; soma $8/8 = 1$, todos não negativos.
**(b)** $f(0) = 1/8$. $f'(s) = (2 + 6s + 8s^3)/8$, $f'(1) = 16/8 = 2$. $\mathbb{P}(\xi\ge2) = 3/8 + 2/8 = 5/8$.
**(c)** $f(s)^2$: coeficiente de $s^0$: $p_0^2 = 1/64$. Coeficiente de $s^1$: $2p_0p_1 = 2\cdot\frac18\cdot\frac28 = \frac{4}{64} = \frac1{16}$.

### Média

**(a)** É Poisson(2). $f(0) = e^{-2} = p_0$. $f'(s) = 2e^{2(s-1)}$, $p_1 = f'(0) = 2e^{-2}$. $f''(s) = 4e^{2(s-1)}$, $p_2 = f''(0)/2 = 2e^{-2}$.
**(b)** $m = f'(1) = 2$.
**(c)** $f(s)^3 = e^{6(s-1)}$: Poisson(6). $\mathbb{P}(Z_{n+1} = 2\mid Z_n=3) = e^{-6}\frac{6^2}{2} = 18e^{-6}$.

### Difícil

**(a)** $f(s) = \frac14\sum_{k\ge0}\left(\frac34\right)^k s^k$, logo $p_k = \frac14\left(\frac34\right)^k$: geométrica em $\{0,1,2,\dots\}$.
**(b)** $f'(s) = \frac{(1/4)(3/4)}{(1-\frac34 s)^2}$, $f'(1) = \frac{3/16}{1/16} = 3$.
**(c)** $f(s)^2 = \frac{1}{16}\cdot\frac{1}{(1-\frac34 s)^2} = \frac{1}{16}\sum_{k\ge0}(k+1)\left(\frac34\right)^k s^k$.
$\mathbb{P}(Z_{n+1}=0) = \frac1{16}$. $\mathbb{P}(Z_{n+1} = 2) = \frac1{16}\cdot 3\cdot\frac9{16} = \frac{27}{256}$.
Conferência: $p_0 = \frac14$, $p_1 = \frac3{16}$, $p_2 = \frac9{64}$. Casos (0,2), (2,0), (1,1): $2\cdot\frac14\cdot\frac9{64} + \left(\frac3{16}\right)^2 = \frac{18}{256}+\frac9{256} = \frac{27}{256}$.
**(d)** $f(s) = s \iff \frac14 = s - \frac34 s^2 \iff 3s^2 - 4s + 1 = 0 \iff (3s-1)(s-1) = 0$. Menor raiz: $q = 1/3$.
