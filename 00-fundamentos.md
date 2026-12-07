# 00 — Fundamentos e algoritmos gerais

Este arquivo é o formulário da lista. Tudo o que aparece nas 15 questões sai daqui.

---

## Parte A — Processo de Galton–Watson (ramificação)

### A.1 O modelo

- $Z_n$ = número de indivíduos na geração $n$.
- Cada indivíduo da geração $n$ tem $\xi$ filhos, com lei $p_k = \mathbb{P}(\xi = k)$, $k = 0,1,2,\dots$
- Os números de filhos são independentes e têm a mesma lei.
- A geração seguinte é formada **só pelos filhos** (os pais saem):

$$
Z_{n+1} = \sum_{i=1}^{Z_n} \xi_i^{(n)}, \qquad \text{com } \sum_{i=1}^{0}(\cdot) = 0.
$$

### A.2 Cadeia de Markov e matriz de transição

$(Z_n)$ é uma cadeia de Markov em $\{0,1,2,\dots\}$ com

$$
p_{ij} = \mathbb{P}(Z_{n+1}=j \mid Z_n = i) = \mathbb{P}(\xi_1 + \dots + \xi_i = j).
$$

**Como montar a linha $i$ da matriz:**
1. A linha $i$ é a lei da soma de $i$ cópias independentes de $\xi$.
2. Linha $0$: sempre $(1,0,0,\dots)$, porque a soma vazia vale zero. Logo $0$ é **absorvente**.
3. Linha $1$: é a própria lei de $\xi$: $(p_0, p_1, p_2, \dots)$.
4. Linha $i \ge 2$: convolução de $i$ cópias de $(p_0,p_1,\dots)$, ou coeficientes de $f(s)^i$.
5. Confira: cada linha soma 1.

Se $\xi \le M$, a partir de $i$ indivíduos só é possível chegar a $0,\dots,iM$. Se $\xi \le 1$, a população nunca cresce e a matriz é finita.

### A.3 Função geradora

$$
f(s) = \mathbb{E}[s^{\xi}] = \sum_{k \ge 0} p_k s^k, \qquad s\in[0,1].
$$

| Quantidade | Significado |
|---|---|
| $f(0) = p_0$ | probabilidade de nenhum filho |
| $f(1) = 1$ | normalização |
| $f'(1) = m = \mathbb{E}\xi$ | média de filhos |
| $f''(1) = \mathbb{E}[\xi(\xi-1)]$ | segundo momento fatorial |
| $\sigma^2 = f''(1) + m - m^2$ | variância de $\xi$ |
| coeficiente de $s^k$ | $p_k$ |

Propriedades fundamentais:
- Dado $Z_n = i$, a geradora de $Z_{n+1}$ é $f(s)^i$ (soma de independentes = produto de geradoras).
- Começando com $Z_0 = 1$, a geradora de $Z_n$ é $f_n = f\circ f \circ \cdots \circ f$ ($n$ vezes).
- Começando com $Z_0 = z$, a geradora de $Z_n$ é $f_n(s)^z$.

### A.4 Média e variância

$$
\mathbb{E}[Z_{n+1}\mid Z_n] = m Z_n, \qquad \mathbb{E}Z_n = z\,m^n.
$$

Classificação: $m<1$ subcrítico, $m=1$ crítico, $m>1$ supercrítico.

Variância (com $Z_0 = 1$), pela lei da variância total $\operatorname{Var}Z_{n+1} = m^2\operatorname{Var}Z_n + \sigma^2\,\mathbb{E}Z_n$:

$$
\operatorname{Var}Z_n =
\begin{cases}
\sigma^2 m^{n-1}\dfrac{m^n-1}{m-1}, & m\neq 1,\\[2mm]
n\sigma^2, & m=1.
\end{cases}
$$

Com $Z_0 = z$, multiplique por $z$ (as $z$ linhagens são independentes).

### A.5 Extinção

- $q_n = \mathbb{P}(Z_n = 0 \mid Z_0=1) = f_n(0)$, e vale a recursão $q_n = f(q_{n-1})$, $q_0 = 0$.
- $T = \inf\{n : Z_n = 0\}$. Como $0$ é absorvente, $\{T\le n\} = \{Z_n = 0\}$, logo $\mathbb{P}(T=n) = q_n - q_{n-1}$.
- $q = \mathbb{P}(\text{extinção}) = \lim q_n$ é a **menor** solução de $f(s) = s$ em $[0,1]$.
- Teorema: se $p_1 < 1$ (lei não degenerada em 1), então $q = 1 \iff m \le 1$. Se $m>1$, $q<1$.
- Com $Z_0 = k$: $\mathbb{P}(\text{extinção}) = q^k$ (linhagens independentes).
- $s = 1$ é **sempre** raiz de $f(s) = s$. Por isso, para resolver, **fatore $(s-1)$**.

### A.6 Algoritmo geral de ramificação

1. Escreva a lei $(p_0,p_1,\dots)$ e confira que soma 1.
2. Escreva $f(s)$.
3. Calcule $m = f'(1)$ e classifique o regime.
4. Se pedirem transições: monte linhas da matriz com $f(s)^i$ ou convolução.
5. Se pedirem extinção até a geração $n$: itere $q_k = f(q_{k-1})$ a partir de $q_0 = 0$.
6. Se pedirem extinção eventual: resolva $f(s) - s = 0$, divida por $(s-1)$, pegue a menor raiz em $[0,1]$. Se $m \le 1$ (e não for $\xi\equiv 1$), já sabe que $q = 1$.
7. Com $k$ ancestrais: eleve a $k$.

---

## Parte B — Distribuição e processo de Poisson

### B.1 Distribuição de Poisson

$Y \sim \text{Poisson}(\lambda)$: $\mathbb{P}(Y = k) = e^{-\lambda}\lambda^k/k!$, $\mathbb{E}Y = \operatorname{Var}Y = \lambda$, geradora $e^{\lambda(s-1)}$.

Soma de Poissons independentes é Poisson com a soma dos parâmetros.

### B.2 Aproximação de Poisson e Le Cam

Se $S = \sum_i X_i$, $X_i \sim \text{Bernoulli}(p_i)$ independentes, e $\lambda = \sum p_i$, então para todo conjunto $A$:

$$
\big|\mathbb{P}(S\in A) - \mathbb{P}(Y\in A)\big| \le \sum_i p_i^2, \qquad Y\sim\text{Poisson}(\lambda).
$$

### B.3 Processo de Poisson de taxa $\lambda$

Definição por contagens:
1. $N(0) = 0$.
2. Incrementos em intervalos disjuntos são independentes.
3. $N(t+s) - N(s) \sim \text{Poisson}(\lambda t)$.

Definição por tempos: os tempos entre chegadas $\tau_1, \tau_2, \dots$ são i.i.d. $\text{Exp}(\lambda)$.

| Objeto | Lei | Média | Variância |
|---|---|---|---|
| $N(t)$ | Poisson$(\lambda t)$ | $\lambda t$ | $\lambda t$ |
| $\tau_i$ | Exp$(\lambda)$ | $1/\lambda$ | $1/\lambda^2$ |
| $T_k = \tau_1+\dots+\tau_k$ | Gama$(k,\lambda)$ | $k/\lambda$ | $k/\lambda^2$ |

Fatos que mais caem:
- **Unidades**: converta a taxa para a unidade de tempo do enunciado antes de tudo.
- **Perda de memória**: $\mathbb{P}(\tau > s + t\mid \tau > s) = \mathbb{P}(\tau > t)$.
- **Dualidade contagem–tempo**: $\{T_k > t\} = \{N(t) \le k-1\}$, logo $\mathbb{P}(T_k>t) = \sum_{j=0}^{k-1} e^{-\lambda t}(\lambda t)^j/j!$.
- **Incrementos vs. acumulados**: $N(10)$ e $N(30)-N(10)$ são independentes; $N(10)$ e $N(30)$ **não** são. Para eventos sobre valores acumulados, reescreva em incrementos.
- $\operatorname{Cov}(N(s), N(t)) = \lambda\min(s,t)$.
- Dado $N(t) = n$, os $n$ instantes são uniformes em $[0,t]$; e $N(s)\mid N(t)=n \sim \text{Bin}(n, s/t)$ para $s<t$.

### B.4 Poisson composto

$S(t) = \sum_{i=1}^{N(t)} Y_i$, com $Y_i$ i.i.d. independentes de $N$:

$$
\mathbb{E}S(t) = \lambda t\,\mathbb{E}Y, \qquad \operatorname{Var}S(t) = \lambda t\,\mathbb{E}[Y^2], \qquad \mathbb{E}[s^{S(t)}] = e^{\lambda t (g_Y(s) - 1)}.
$$

Atenção: a variância usa $\mathbb{E}[Y^2]$, **não** $\operatorname{Var}Y$.

### B.5 Afinamento (thinning)

Cada ponto de um Poisson($\lambda$) é marcado tipo $1$ com probabilidade $p$, **independentemente de tudo**. Então:
- pontos tipo 1 formam Poisson($\lambda p$);
- pontos tipo 2 formam Poisson($\lambda(1-p)$);
- os dois processos são **independentes**.

Generaliza para $r$ tipos com probabilidades $p_1,\dots,p_r$.

### B.6 Superposição

Se $N_1,\dots,N_r$ são Poisson independentes de taxas $\lambda_1,\dots,\lambda_r$:
- $N_1+\dots+N_r$ é Poisson($\lambda_1+\dots+\lambda_r$);
- o primeiro ponto do processo reunido é do tipo $j$ com probabilidade $\lambda_j/\sum\lambda_i$;
- os tipos dos pontos sucessivos são i.i.d. com essas probabilidades, independentes dos instantes.

Superposição e afinamento são operações inversas: um processo reunido de taxa $\Lambda$ com marcas i.i.d. é o mesmo que processos independentes de taxas $\Lambda p_j$.

### B.7 Algoritmo geral para Poisson

1. **Unidades**: escreva a taxa na unidade de tempo pedida.
2. **Identifique o objeto**: contagem ($N$), tempo ($T_k$ ou $\tau$), soma ($S$), processo marcado (afinamento) ou reunido (superposição).
3. **Reescreva eventos em incrementos disjuntos** sempre que aparecerem vários instantes.
4. **Use a dualidade** $\{T_k>t\} = \{N(t)<k\}$ quando pedirem probabilidade de tempo.
5. **Use perda de memória** quando o enunciado disser "já se passou tanto tempo sem chegadas".
6. **Com tipos**: decida se é afinamento (um fluxo dividido) ou superposição (fluxos reunidos) e use independência.
7. **Teste de Poisson**: se média ≠ variância, ou se há saltos de tamanho diferente de 1, não é processo de Poisson simples.
