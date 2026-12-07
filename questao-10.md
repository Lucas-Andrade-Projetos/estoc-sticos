# Questão 10 — A espera pela terceira chegada

> Poisson de taxa 2 por hora. $T_k$ = instante da $k$-ésima chegada (horas).

## 1. O que a questão cobra

- Perda de memória da exponencial.
- $T_k$ como soma de $k$ exponenciais: lei gama.
- **Dualidade** entre tempos e contagens: $\{T_k>t\} = \{N(t)\le k-1\}$.

## 2. Teoria necessária

- $\tau_i\sim\text{Exp}(\lambda)$ i.i.d.: $\mathbb{P}(\tau>t) = e^{-\lambda t}$, média $1/\lambda$.
- Perda de memória: $\mathbb{P}(\tau>s+t\mid\tau>s) = \mathbb{P}(\tau>t)$.
- $T_k = \tau_1+\dots+\tau_k\sim\text{Gama}(k,\lambda)$, densidade $\frac{\lambda^kt^{k-1}e^{-\lambda t}}{(k-1)!}$, média $k/\lambda$, variância $k/\lambda^2$.
- Dualidade: "a $k$-ésima chegada ainda não ocorreu no instante $t$" é o mesmo que "até $t$ houve no máximo $k-1$ chegadas":

$$
\mathbb{P}(T_k>t) = \mathbb{P}(N(t)\le k-1) = \sum_{j=0}^{k-1}e^{-\lambda t}\frac{(\lambda t)^j}{j!}.
$$

- Dado $N(t) = 1$, o instante da chegada é uniforme em $[0,t]$.

## 3. Como montar o problema

Classifique a pergunta antes de calcular:

| Tipo de pergunta | Ferramenta |
|---|---|
| "já se passou $s$ sem chegada; prob. de esperar mais $t$" | perda de memória: $e^{-\lambda t}$ |
| média/variância de $T_k$ | soma de exponenciais |
| $\mathbb{P}(T_k>t)$ ou $\mathbb{P}(T_k\le t)$ | dualidade com $N(t)$ |
| $\mathbb{P}(a<T_k\le b)$ | $\mathbb{P}(T_k>a) - \mathbb{P}(T_k>b)$ |
| informação sobre contagem em um instante intermediário | incrementos independentes a partir desse instante |

## 4. Algoritmo para a prova

1. Taxa na unidade certa.
2. Classifique a pergunta (tabela acima).
3. Para probabilidade de tempo: troque por contagem pela dualidade. **Desenhe:** $T_k>t$ significa que no intervalo $[0,t]$ cabem no máximo $k-1$ pontos.
4. Some as massas de Poisson necessárias.
5. Com informação parcial (ex.: "até $1/2$ houve 1 chegada"), conte quantas chegadas ainda faltam e use o incremento a partir daí.

## 5. Resolução comentada da questão original

**(a)** Evento conhecido: $\{T_1>1/2\}$. Pela perda de memória, $\mathbb{P}(T_1>3/4\mid T_1>1/2) = \mathbb{P}(T_1>1/4) = e^{-2\cdot1/4} = e^{-1/2}$.

**(b)** $T_3 = \tau_1+\tau_2+\tau_3$, $\tau_i\sim\text{Exp}(2)$ independentes. $T_3\sim\text{Gama}(3,2)$, $\mathbb{E}T_3 = 3/2$ hora.

**(c)** $\{T_3>1\} = \{N(1)\le2\}$: a contagem pode ser 0, 1 ou 2. $\mathbb{P}(T_3>1) = e^{-2}\left(1 + 2 + \frac{4}{2}\right) = 5e^{-2}\approx0{,}677$.

## 6. Armadilhas

- Na dualidade, usar $N(t)\le k$ em vez de $N(t)\le k-1$.
- Na perda de memória, calcular $e^{-\lambda\cdot(3/4)}$ em vez de usar só o tempo adicional.
- Confundir taxa com média: $\text{Exp}(2)$ tem média $1/2$, não 2.

---

## 7. Variações

### Variação fácil

Ônibus passam segundo Poisson de taxa 3 por hora.

(a) Probabilidade de o primeiro ônibus demorar mais de 20 minutos.
(b) Você já espera há uma hora. Probabilidade de esperar pelo menos mais 10 minutos.
(c) Tempo médio até o segundo ônibus.

### Variação média

Taxa 2 por hora.

(a) Calcule $\mathbb{P}(T_2\le1)$ pela dualidade.
(b) Calcule $\operatorname{Var}T_3$.
(c) Calcule $\mathbb{P}(1<T_3\le2)$.

> Pense antes: $\{1<T_3\le2\} = \{T_3>1\}\setminus\{T_3>2\}$.

### Variação difícil

Taxa 2 por hora.

(a) Sabe-se que na primeira hora chegou exatamente uma amostra. Qual é a probabilidade de ela ter chegado nos primeiros 15 minutos?
(b) Sabe-se que na primeira meia hora chegou exatamente uma amostra. Calcule $\mathbb{P}(T_3>1)$ com essa informação.
(c) Sabe-se que na primeira hora não chegou nenhuma amostra. Calcule $\mathbb{E}[T_3\mid N(1) = 0]$.
(d) Derive a densidade de $T_3$ a partir de $\mathbb{P}(T_3\le t) = 1 - \mathbb{P}(N(t)\le2)$ e confirme que é a densidade gama.

---

## 8. Resoluções das variações

### Fácil

**(a)** 20 min $= 1/3$ h. $e^{-3\cdot1/3} = e^{-1}\approx0{,}368$.
**(b)** Perda de memória: $e^{-3\cdot1/6} = e^{-1/2}\approx0{,}607$. A hora já esperada não importa.
**(c)** $\mathbb{E}T_2 = 2/3$ h $= 40$ min.

### Média

**(a)** $\mathbb{P}(T_2\le1) = \mathbb{P}(N(1)\ge2) = 1 - e^{-2}(1+2) = 1 - 3e^{-2}\approx0{,}594$.
**(b)** $\operatorname{Var}T_3 = 3/\lambda^2 = 3/4$.
**(c)** $\mathbb{P}(T_3>1) = 5e^{-2}$. $\mathbb{P}(T_3>2) = \mathbb{P}(N(2)\le2) = e^{-4}(1+4+8) = 13e^{-4}$. Diferença: $5e^{-2} - 13e^{-4}\approx0{,}6767 - 0{,}2381 = 0{,}4386$.

### Difícil

**(a)** Dado $N(1) = 1$, $T_1$ é uniforme em $[0,1]$. $\mathbb{P}(T_1\le1/4\mid N(1)=1) = 1/4$.
Conta direta: $\frac{\mathbb{P}(N(1/4)=1,\ N(1)-N(1/4) = 0)}{\mathbb{P}(N(1) = 1)} = \frac{(e^{-1/2}\cdot\frac12)(e^{-3/2})}{2e^{-2}} = \frac14$.

**(b)** Com uma chegada até $1/2$, $T_3>1$ exige no máximo **mais uma** chegada em $(1/2,1]$. Esse incremento é Poisson(1), independente: $\mathbb{P} = e^{-1}(1+1) = 2e^{-1}\approx0{,}736$.

**(c)** Dado $N(1) = 0$, nenhuma das três chegadas ocorreu; pela perda de memória o processo recomeça em $t=1$: $T_3 = 1 + T_3'$, com $T_3'\sim\text{Gama}(3,2)$. Média $1 + 3/2 = 5/2$ horas.

**(d)** $F(t) = 1 - e^{-2t}(1 + 2t + 2t^2)$.
$F'(t) = 2e^{-2t}(1+2t+2t^2) - e^{-2t}(2 + 4t) = e^{-2t}(2 + 4t + 4t^2 - 2 - 4t) = 4t^2e^{-2t}$.
Gama(3,2): $\frac{2^3t^2e^{-2t}}{2!} = 4t^2e^{-2t}$. Coincide.
