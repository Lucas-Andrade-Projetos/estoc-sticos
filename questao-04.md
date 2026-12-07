# Questão 4 — Desaparecer até a segunda geração

> Lei da Questão 2 (0, 1, 2 filhos com 1/2, 1/3, 1/6), $Z_0 = 1$, $T = \inf\{n\ge0 : Z_n = 0\}$.

## 1. O que a questão cobra

- A recursão $q_n = f(q_{n-1})$ para a probabilidade de extinção **até** a geração $n$.
- A relação entre o tempo de extinção $T$ e os eventos $\{Z_n = 0\}$.
- A diferença entre extinção **eventual** (limite) e extinção **até** uma geração fixa.

## 2. Teoria necessária

- $q_n = \mathbb{P}(Z_n = 0\mid Z_0 = 1) = f_n(0)$.
- **Por que $q_n = f(q_{n-1})$**: condicione na primeira geração. Se $Z_1 = k$, cada um dos $k$ filhos inicia uma linhagem independente, que precisa se extinguir em $n-1$ gerações: probabilidade $q_{n-1}^k$. Somando: $q_n = \sum_k p_k q_{n-1}^k = f(q_{n-1})$.
- Como $0$ é absorvente: $\{T\le n\} = \{Z_n=0\}$, logo $\mathbb{P}(T\le n) = q_n$ e $\mathbb{P}(T = n) = q_n - q_{n-1}$.
- $q_n$ cresce e converge para $q$ (probabilidade de extinção eventual).
- Com $Z_0 = k$: $\mathbb{P}(Z_n = 0) = q_n^k$.

## 3. Como montar o problema

Monte uma **tabela de iteração** — é a forma mais segura na prova:

| $n$ | $q_n = f(q_{n-1})$ | $\mathbb{P}(T = n) = q_n - q_{n-1}$ |
|---|---|---|
| 0 | 0 | — |
| 1 | $f(0)$ | $q_1$ |
| 2 | $f(q_1)$ | $q_2 - q_1$ |
| 3 | $f(q_2)$ | $q_3 - q_2$ |

## 4. Algoritmo para a prova

1. Escreva $f(s)$.
2. $q_0 = 0$, $q_1 = f(0) = p_0$.
3. Itere $q_n = f(q_{n-1})$ preenchendo a tabela. Trabalhe com frações até onde der.
4. $\mathbb{P}(T = n) = q_n - q_{n-1}$; $\mathbb{P}(T > n) = 1 - q_n$.
5. Para $Z_0 = k$: substitua $q_n$ por $q_n^k$ (inclusive em $\mathbb{P}(T=n) = q_n^k - q_{n-1}^k$).
6. Extinção eventual: se $m\le1$ (não degenerado), $q = 1$; senão, menor raiz de $f(s) = s$.

## 5. Resolução comentada da questão original

**(a)** $f(s) = \frac12 + \frac s3 + \frac{s^2}6$. $q_1 = f(0) = \frac12$. $q_2 = f(1/2) = \frac12 + \frac16 + \frac1{24} = \frac{17}{24}$.

**(b)** Se a população zera até a geração 2, fica em zero na geração 2 (absorvente); e se está em zero na geração 2, zerou em algum momento $\le 2$. Logo $\{T\le2\} = \{Z_2 = 0\}$ e $\mathbb{P}(T=2) = q_2 - q_1 = \frac{17}{24} - \frac{12}{24} = \frac{5}{24}$.

**(c)** $m = 2/3 < 1$, então a extinção eventual tem probabilidade 1. Mas $q_2 = 17/24 < 1$: com probabilidade $7/24$ a população ainda vive na geração 2 e morre depois. "Certa" é sobre $T<\infty$, não sobre $T\le 2$.

## 6. Armadilhas

- Calcular $q_2 = f(0)^2$. Errado: $q_2 = f(f(0))$ (composição, não potência).
- Confundir $\mathbb{P}(T=2)$ com $\mathbb{P}(Z_2 = 0)$.
- Com $Z_0 = k$, fazer $\mathbb{P}(T=n) = (q_n - q_{n-1})^k$. Errado: é $q_n^k - q_{n-1}^k$.

---

## 7. Variações

### Variação fácil

Cada indivíduo tem 0, 1 ou 2 filhos, cada um com probabilidade $1/3$. $Z_0 = 1$.

(a) Escreva $f$, calcule $m$ e classifique.
(b) Calcule $q_1$, $q_2$ e $\mathbb{P}(T = 2)$.
(c) Qual é a probabilidade de extinção eventual?

### Variação média

Lei da questão original, agora com $Z_0 = 2$.

(a) Calcule $\mathbb{P}(Z_2 = 0)$ e $\mathbb{P}(T = 2)$.
(b) Calcule $q_3$ (a partir de um indivíduo) e $\mathbb{P}(T = 3)$ a partir de dois indivíduos.
(c) Um colega calculou $\mathbb{P}(T=2\mid Z_0 = 2) = (5/24)^2$. Explique o erro.

> Pense antes: "extinta exatamente na geração 2" com duas linhagens significa que as duas morreram até a geração 2 e **não** ambas até a geração 1.

### Variação difícil

(a) Para a lei Binomial$(2, 2/3)$ (Questão 5), com $Z_0 = 1$, monte a tabela de $q_0, q_1, q_2, q_3$ e calcule $\mathbb{P}(T = 3)$.
(b) Ainda nessa lei, calcule $\mathbb{P}(T = \infty)$ e $\mathbb{P}(4 \le T < \infty)$.
(c) Volte à lei da questão original (subcrítica). Mostre que $\mathbb{P}(T > n)\le m^n$ e conclua que $\mathbb{E}T \le 3$.

> Pense antes: para (c), $\{T > n\} = \{Z_n\ge1\}$; e para variável inteira não negativa, $\mathbb{E}T = \sum_{n\ge0}\mathbb{P}(T>n)$.

---

## 8. Resoluções das variações

### Fácil

**(a)** $f(s) = \frac{1+s+s^2}{3}$, $m = \frac{0+1+2}{3} = 1$: crítico.
**(b)** $q_1 = \frac13$. $q_2 = f(1/3) = \frac{1 + 1/3 + 1/9}{3} = \frac{13/9}{3} = \frac{13}{27}$. $\mathbb{P}(T=2) = \frac{13}{27} - \frac{9}{27} = \frac4{27}$.
**(c)** Crítico e não degenerado ($p_1 = 1/3 < 1$): $q = 1$. Confirmação: $f(s) - s = \frac{1 - 2s + s^2}{3} = \frac{(1-s)^2}{3}$, única raiz em $[0,1]$ é $1$.

### Média

**(a)** $\mathbb{P}(Z_2 = 0) = q_2^2 = \left(\frac{17}{24}\right)^2 = \frac{289}{576}$. $\mathbb{P}(T = 2) = q_2^2 - q_1^2 = \frac{289}{576} - \frac{144}{576} = \frac{145}{576}$.

**(b)** $q_3 = f(17/24) = \frac12 + \frac{17}{72} + \frac{289}{3456} = \frac{1728 + 816 + 289}{3456} = \frac{2833}{3456}\approx 0{,}8197$.
$\mathbb{P}(T=3\mid Z_0=2) = q_3^2 - q_2^2 \approx 0{,}6720 - 0{,}5017 = 0{,}1702$.

**(c)** $(5/24)^2$ é a probabilidade de **as duas** linhagens morrerem exatamente na geração 2. Mas a população também morre exatamente na geração 2 se uma linhagem morre na geração 1 e a outra na 2. O evento correto é "ambas mortas até 2" menos "ambas mortas até 1": $q_2^2 - q_1^2$.

### Difícil

**(a)** $f(s) = \left(\frac13 + \frac23 s\right)^2$.

| $n$ | $q_n$ | aproximação |
|---|---|---|
| 0 | 0 | 0 |
| 1 | $(1/3)^2 = 1/9$ | 0,1111 |
| 2 | $\left(\frac13 + \frac2{27}\right)^2 = \left(\frac{11}{27}\right)^2 = \frac{121}{729}$ | 0,1660 |
| 3 | $\left(\frac13 + \frac{242}{2187}\right)^2 = \left(\frac{971}{2187}\right)^2$ | 0,1971 |

$\mathbb{P}(T = 3) = q_3 - q_2\approx 0{,}0311$.

**(b)** $q = 1/4$ (Questão 5), logo $\mathbb{P}(T=\infty) = 3/4$. $\mathbb{P}(4\le T<\infty) = q - q_3 \approx 0{,}25 - 0{,}1971 = 0{,}0529$.

**(c)** $\mathbb{P}(T>n) = \mathbb{P}(Z_n\ge1)\le\mathbb{E}Z_n = m^n$ (Markov, pois $Z_n$ é inteiro não negativo). Logo

$$
\mathbb{E}T = \sum_{n\ge0}\mathbb{P}(T>n)\le\sum_{n\ge0}\left(\tfrac23\right)^n = \frac{1}{1-2/3} = 3.
$$

Interpretação: no regime subcrítico a extinção não só é certa como acontece, em média, em poucas gerações.
