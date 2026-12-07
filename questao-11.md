# Questão 11 — Um contador que registra apenas presença

> Poisson de taxa 2 por minuto durante 1 minuto. O minuto é dividido em $n$ intervalos iguais; o aparelho marca cada intervalo com pelo menos uma chegada. $K_n$ = número de marcas, $N$ = total de partículas.

## 1. O que a questão cobra

- Transformar um processo de Poisson em ensaios de Bernoulli independentes (intervalos disjuntos).
- Calcular perdas esperadas: $\mathbb{E}(N - K_n)$.
- Limite: com intervalos pequenos, o aparelho conta quase tudo. Usar $\mathbb{P}(X\ge1)\le\mathbb{E}X$.

## 2. Teoria necessária

- Cada intervalo tem duração $1/n$, contagem $\text{Poisson}(\lambda/n)$, e os intervalos são independentes.
- Intervalo marcado $\iff$ contagem $\ge1$: probabilidade $1 - e^{-\lambda/n}$.
- $K_n$ = soma de $n$ indicadores independentes: $\text{Bin}(n, 1 - e^{-\lambda/n})$.
- Limite útil: $\frac{1-e^{-x}}{x}\to1$ quando $x\to0$; e $1 - e^{-x} = x - \frac{x^2}{2}+\dots$
- Para $X$ inteiro e $X\ge0$: $\mathbb{P}(X\ge1)\le\mathbb{E}X$.

## 3. Como montar o problema

1. **Discretize**: intervalo $j$, contagem $C_j\sim\text{Poisson}(\lambda/n)$, independentes, $N = \sum C_j$.
2. **Indicador**: $M_j = \mathbf{1}\{C_j\ge1\}$, $K_n = \sum M_j$.
3. **Perda por intervalo**: $C_j - M_j$ = partículas não registradas no intervalo $j$ (todas menos a primeira).
4. **Esperança**: $\mathbb{E}(N - K_n) = \lambda - n(1 - e^{-\lambda/n})$.
5. **Evento "contou tudo"**: $\{K_n = N\} = \{C_j\le1\text{ para todo } j\}$. Pela independência, $\mathbb{P}(K_n = N) = \left[e^{-\lambda/n}(1+\lambda/n)\right]^n = e^{-\lambda}(1+\lambda/n)^n$.

## 4. Algoritmo para a prova

1. Parâmetro de cada intervalo: $\lambda\cdot(\text{duração})$.
2. Probabilidade de marca: $1 - e^{-\lambda/n}$. Lei de $K_n$: binomial.
3. $\mathbb{E}(N - K_n) = \mathbb{E}N - \mathbb{E}K_n$.
4. Limite: substitua $x = \lambda/n$ e use $(1 - e^{-x})/x\to1$.
5. Probabilidade de erro: $\mathbb{P}(K_n\neq N)\le\mathbb{E}(N-K_n)$, ou exata via "todo intervalo tem no máximo uma".

## 5. Resolução comentada da questão original

**(a)** Cada intervalo: Poisson$(2/n)$; marca com probabilidade $1 - e^{-2/n}$. Intervalos disjuntos são independentes, logo $K_n\sim\text{Bin}(n, 1-e^{-2/n})$.

**(b)** $\mathbb{E}(N - K_n) = 2 - n(1 - e^{-2/n})$. É o número médio de partículas perdidas: em cada intervalo ocupado, só a primeira é registrada.

**(c)** Com $x = 2/n\to0$: $n(1 - e^{-2/n}) = 2\cdot\frac{1-e^{-x}}{x}\to2$. Logo $\mathbb{E}(N-K_n)\to0$. Como $N - K_n\ge0$ é inteiro, $\mathbb{P}(K_n\neq N) = \mathbb{P}(N - K_n\ge1)\le\mathbb{E}(N-K_n)\to0$.

## 6. Armadilhas

- Usar parâmetro $\lambda$ em cada intervalo, em vez de $\lambda/n$.
- Afirmar $K_n\sim\text{Poisson}$. É binomial: $K_n\le n$.
- Esquecer que $N - K_n\ge0$ e inteiro é o que permite a desigualdade de Markov na forma $\mathbb{P}(\ge1)\le\mathbb{E}$.

---

## 7. Variações

### Variação fácil

Taxa 3 por minuto, 1 minuto, $n = 3$ intervalos.

(a) Probabilidade de um intervalo ser marcado e lei de $K_3$.
(b) $\mathbb{E}K_3$ e $\mathbb{E}(N - K_3)$.
(c) Probabilidade de os três intervalos serem marcados.

### Variação média

Taxa 2 por minuto, 1 minuto.

(a) Mostre que $\mathbb{P}(K_n = N) = e^{-2}(1 + 2/n)^n$.
(b) Calcule para $n = 4$ e compare com a cota $1 - \mathbb{E}(N - K_4)$.
(c) Calcule o limite de $\mathbb{P}(K_n = N)$ quando $n\to\infty$ usando um limite fundamental.

> Pense antes: "o aparelho contou tudo" significa que nenhum intervalo recebeu duas ou mais partículas.

### Variação difícil

Taxa 2 por minuto, 1 minuto.

(a) Usando a cota $\mathbb{P}(K_n\neq N)\le\mathbb{E}(N - K_n)$, qual é o menor $n$ que garante erro de no máximo $5\%$? (Use calculadora ou a aproximação de (b).)
(b) Mostre, por Taylor, que $\mathbb{E}(N - K_n)\approx 2/n$ para $n$ grande. Que $n$ essa aproximação sugere?
(c) Pela fórmula exata da variação média, qual é o menor $n$ com $\mathbb{P}(K_n\neq N)\le0{,}05$? Compare com (a) e explique por que a cota dá um $n$ maior.

---

## 8. Resoluções das variações

### Fácil

**(a)** Cada intervalo: Poisson(1). Marca: $1 - e^{-1}\approx0{,}632$. $K_3\sim\text{Bin}(3, 1 - e^{-1})$.
**(b)** $\mathbb{E}K_3 = 3(1 - e^{-1})\approx1{,}896$. $\mathbb{E}(N - K_3) = 3 - 1{,}896 = 1{,}104$.
**(c)** $(1 - e^{-1})^3\approx0{,}253$.

### Média

**(a)** $\{K_n = N\} = \bigcap_j\{C_j\le1\}$. $\mathbb{P}(C_j\le1) = e^{-2/n}(1 + 2/n)$. Independência: $\left[e^{-2/n}(1+2/n)\right]^n = e^{-2}(1+2/n)^n$.
**(b)** $n = 4$: $e^{-2}(1{,}5)^4 = 5{,}0625e^{-2}\approx0{,}685$. Cota: $\mathbb{E}(N-K_4) = 2 - 4(1 - e^{-1/2})\approx0{,}426$, logo $\mathbb{P}(K_4 = N)\ge0{,}574$. O valor exato $0{,}685$ respeita a cota.
**(c)** $(1 + 2/n)^n\to e^2$. Logo $\mathbb{P}(K_n = N)\to e^{-2}e^2 = 1$.

### Difícil

**(a)** $\mathbb{E}(N - K_n) = 2 - n(1 - e^{-2/n})$. Valores: $n = 39$: $0{,}0504$; $n = 40$: $0{,}0492$. Menor $n$: $40$.
**(b)** $1 - e^{-x} = x - \frac{x^2}{2} + O(x^3)$. Com $x = 2/n$: $n(1-e^{-2/n}) = 2 - \frac{2}{n} + O(1/n^2)$. Logo $\mathbb{E}(N - K_n)\approx\frac2n$, e $\frac2n\le0{,}05\iff n\ge40$.
**(c)** $1 - e^{-2}(1+2/n)^n$: $n = 37$: $\approx0{,}0508$; $n = 38$: $\approx0{,}0496$. Menor $n$: $38$. A cota de Markov conta cada partícula perdida, enquanto o evento só pergunta se houve **alguma** perda; quando há perdas múltiplas, a esperança supera a probabilidade. Por isso a cota é conservadora.
