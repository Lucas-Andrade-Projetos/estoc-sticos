# Questão 1 — Indivíduos, gerações e o estado zero

> População com 2 indivíduos. Cada indivíduo tem 1 filho com probabilidade 3/4 e nenhum com probabilidade 1/4. Os filhos substituem a geração anterior.

## 1. O que a questão cobra

- Entender o que é $Z_n$ (tamanho da geração, não população acumulada).
- Ver o processo como **cadeia de Markov** e saber montar a **matriz de transição**.
- Entender por que $0$ é absorvente.

## 2. Teoria necessária

$$
Z_{n+1} = \sum_{i=1}^{Z_n}\xi_i, \qquad p_{ij} = \mathbb{P}(\xi_1+\dots+\xi_i = j).
$$

- **Estado absorvente**: estado $a$ com $p_{aa} = 1$. Uma vez lá, não sai mais.
- Se $\xi \sim \text{Bernoulli}(p)$, a soma de $i$ cópias é $\text{Binomial}(i,p)$, logo $p_{ij} = \binom{i}{j}p^j(1-p)^{i-j}$.
- Linha $i$ da matriz = lei de $Z_{n+1}$ dado $Z_n = i$. Cada linha soma 1.

## 3. Como montar o problema

| Enunciado | Matemática |
|---|---|
| "começa com dois indivíduos" | $Z_0 = 2$ |
| "um filho com prob. 3/4, nenhum com 1/4" | $\xi\in\{0,1\}$, $p_0 = 1/4$, $p_1 = 3/4$ |
| "os filhos substituem a geração anterior" | $Z_{n+1}$ conta só os filhos |
| "transição de $i$ para $j$" | $\mathbb{P}(\text{Bin}(i, 3/4) = j)$ |

Como $\xi \le 1$, ninguém tem mais de um filho, então $Z_{n+1} \le Z_n$. Partindo de 2, a cadeia vive em $\{0,1,2\}$ e a matriz é $3\times 3$:

$$
P = \begin{pmatrix}
p_{00} & p_{01} & p_{02}\\
p_{10} & p_{11} & p_{12}\\
p_{20} & p_{21} & p_{22}
\end{pmatrix}
=
\begin{pmatrix}
1 & 0 & 0\\
1/4 & 3/4 & 0\\
1/16 & 6/16 & 9/16
\end{pmatrix}.
$$

Como cada linha foi obtida:
- linha 0: zero indivíduos, zero filhos, com certeza;
- linha 1: lei de $\xi$;
- linha 2: $\text{Bin}(2, 3/4)$: $(1/4)^2$, $2\cdot\frac34\cdot\frac14$, $(3/4)^2$.

## 4. Algoritmo para a prova

1. Identifique $Z_0$ e a lei de $\xi$.
2. Determine quais estados são alcançáveis (se $\xi \le 1$, a cadeia não cresce).
3. Linha 0: $(1,0,0,\dots)$.
4. Linha 1: $(p_0, p_1, p_2,\dots)$.
5. Linha $i$: lei da soma de $i$ cópias (binomial se $\xi$ é Bernoulli; senão, convolução ou coeficientes de $f(s)^i$).
6. Confira que cada linha soma 1.
7. Para probabilidades em duas gerações: use $P^2$ (Chapman–Kolmogorov) ou o argumento das linhagens independentes.

## 5. Resolução comentada da questão original

**(a)** $Z_0 = 2$: há dois indivíduos na geração inicial. $\{Z_1 = 1\}$: a geração 1 tem exatamente um indivíduo (um dos dois teve filho, o outro não). Na trajetória descrita: um teve filho, logo $Z_1 = 1$; esse filho não se reproduz, logo $Z_2 = 0$.

**(b)** Se $Z_n = 0$, não há quem produza filhos: a soma é vazia e $Z_{n+1} = 0$. Então $p_{00} = 1$, e 0 é absorvente.

**(c)** Dado $Z_n = 2$, $Z_{n+1}\sim \text{Bin}(2, 3/4)$:

$$
p_{20} = \tfrac{1}{16},\quad p_{21} = 2\cdot\tfrac34\cdot\tfrac14 = \tfrac{6}{16} = \tfrac38,\quad p_{22} = \tfrac{9}{16}, \qquad \tfrac{1+6+9}{16} = 1.
$$

## 6. Armadilhas

- Contar $Z_1$ como "pais + filhos". Os pais **saem**.
- Esquecer o fator 2 em $p_{21}$: há dois modos (o primeiro tem filho e o segundo não, ou o contrário).
- Pensar que 0 é absorvente "porque a probabilidade é pequena de sair". Não: é **impossível** sair, $p_{00}=1$ exatamente.

---

## 7. Variações

### Variação fácil

Uma população começa com $Z_0 = 3$. Cada indivíduo tem 1 filho com probabilidade $2/3$ e nenhum com probabilidade $1/3$.

(a) Quais são os estados possíveis da cadeia? Justifique.
(b) Monte a matriz de transição completa.
(c) Verifique que todas as linhas somam 1 e identifique os estados absorventes.

> Pense antes: qual é a lei da soma de $i$ variáveis Bernoulli independentes?

### Variação média

Mesmo modelo da variação fácil ($Z_0 = 3$, $\xi\sim\text{Bernoulli}(2/3)$).

(a) Calcule $\mathbb{P}(Z_2 = 0)$ usando a matriz $P^2$ (só a entrada necessária).
(b) Calcule a mesma probabilidade pensando em linhagens independentes. Os resultados coincidem?
(c) Calcule $\mathbb{P}(Z_2 = 3)$ dos dois jeitos.

> Pense antes: para a linha do indivíduo inicial estar viva na geração 2, o que precisa acontecer?

### Variação difícil

Cada indivíduo tem 0, 1 ou 2 filhos com probabilidades $1/4$, $1/2$, $1/4$. Começamos com $Z_0 = 1$.

(a) Por que agora o espaço de estados é infinito? Até que estado se pode chegar a partir de $i$ em um passo?
(b) Monte as linhas 0, 1 e 2 da matriz de transição.
(c) Calcule $\mathbb{P}(Z_2 = 2)$ condicionando em $Z_1$.
(d) Calcule $\mathbb{P}(Z_2 = 0)$ de dois jeitos: pela matriz e por $f(f(0))$.

> Pense antes: a linha 2 é a convolução da lei $(1/4,1/2,1/4)$ com ela mesma. Monte uma tabela 3×3 dos pares (filhos do 1º, filhos do 2º).

---

## 8. Resoluções das variações

### Fácil

**(a)** Como $\xi\le 1$, $Z_{n+1}\le Z_n$. Partindo de 3, os estados são $\{0,1,2,3\}$.

**(b)** $p_{ij} = \binom{i}{j}(2/3)^j(1/3)^{i-j}$:

$$
P=\begin{pmatrix}
1 & 0 & 0 & 0\\
1/3 & 2/3 & 0 & 0\\
1/9 & 4/9 & 4/9 & 0\\
1/27 & 6/27 & 12/27 & 8/27
\end{pmatrix}.
$$

Linha 3, passo a passo: $(1/3)^3 = 1/27$; $3\cdot(2/3)(1/3)^2 = 6/27$; $3\cdot(2/3)^2(1/3) = 12/27$; $(2/3)^3 = 8/27$.

**(c)** Somas: $1$; $1/3+2/3 = 1$; $(1+4+4)/9 = 1$; $(1+6+12+8)/27 = 1$. Único absorvente: $0$. (Repare que a matriz é triangular inferior: a população só pode diminuir.)

### Média

**(a)** $\mathbb{P}(Z_2=0\mid Z_0=3) = (P^2)_{30} = \sum_k p_{3k}\,p_{k0}$:

$$
= \tfrac{1}{27}\cdot 1 + \tfrac{6}{27}\cdot\tfrac13 + \tfrac{12}{27}\cdot\tfrac19 + \tfrac{8}{27}\cdot\tfrac{1}{27}
= \tfrac{27}{729} + \tfrac{54}{729} + \tfrac{36}{729} + \tfrac{8}{729} = \tfrac{125}{729}.
$$

Note que só a coluna 0 de $P$ e a linha 3 de $P$ foram usadas: não é preciso calcular $P^2$ inteira.

**(b)** Cada linhagem está viva na geração 2 somente se o ancestral teve filho e esse filho teve filho: probabilidade $(2/3)^2 = 4/9$. Extinta até a geração 2: $5/9$. Três linhagens independentes: $(5/9)^3 = 125/729$. Coincide.

**(c)** $Z_2 = 3$ exige as três linhagens vivas: $(4/9)^3 = 64/729$. Pela matriz, só $k=3$ contribui (de $k<3$ não se volta a 3): $p_{33}\cdot p_{33} = (8/27)^2 = 64/729$.

### Difícil

**(a)** Um indivíduo pode ter 2 filhos, então a população pode dobrar. A partir de $i$, em um passo, chega-se a $\{0,1,\dots,2i\}$. Sem limite superior, o espaço é $\{0,1,2,\dots\}$.

**(b)** Linha 0: $(1,0,0,\dots)$. Linha 1: $(1/4, 1/2, 1/4, 0, \dots)$.
Linha 2: tabela dos pares (filhos do 1º, filhos do 2º), produto das probabilidades:

| | 0 (1/4) | 1 (1/2) | 2 (1/4) |
|---|---|---|---|
| **0 (1/4)** | soma 0: 1/16 | soma 1: 2/16 | soma 2: 1/16 |
| **1 (1/2)** | soma 1: 2/16 | soma 2: 4/16 | soma 3: 2/16 |
| **2 (1/4)** | soma 2: 1/16 | soma 3: 2/16 | soma 4: 1/16 |

Agrupando pela soma: linha 2 $= (1/16,\ 4/16,\ 6/16,\ 4/16,\ 1/16)$ nos estados $0,\dots,4$. Equivalente: coeficientes de $f(s)^2 = \left(\frac{(1+s)^2}{4}\right)^2 = \frac{(1+s)^4}{16}$.

**(c)** $\mathbb{P}(Z_2=2) = \sum_k \mathbb{P}(Z_1 = k)\,p_{k2} = \tfrac14\cdot 0 + \tfrac12\cdot\tfrac14 + \tfrac14\cdot\tfrac{6}{16} = \tfrac{8}{64}+\tfrac{6}{64} = \tfrac{7}{32}.$

**(d)** Pela matriz: $\sum_k \mathbb{P}(Z_1=k)p_{k0} = \tfrac14\cdot1 + \tfrac12\cdot\tfrac14 + \tfrac14\cdot\tfrac1{16} = \tfrac{16+8+1}{64} = \tfrac{25}{64}$.
Pela geradora: $f(s) = \frac{1+2s+s^2}{4}$, $f(0)=1/4$, $f(1/4) = \frac{1 + 1/2 + 1/16}{4} = \frac{25/16}{4} = \frac{25}{64}$. Coincide: a composição $f(f(0))$ é exatamente a conta da matriz organizada de outra forma.
