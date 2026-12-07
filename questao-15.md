# Questão 15 — Um incidente, dois alarmes

> Incidentes de três tipos (só A, só B, ambos) formam Poisson independentes. Por hora: A toca 4 vezes, B toca 3 vezes, ocorrem 6 incidentes distintos.

## 1. O que a questão cobra

Questão de síntese: junta superposição, afinamento, Poisson composto e covariância.

- Inclusão–exclusão aplicada a **taxas**.
- Dependência criada por um componente comum (choque comum).
- Soma ponderada de Poissons independentes não é Poisson.
- Covariância por bilinearidade (e, de forma organizada, por matrizes).

## 2. Teoria necessária

Sejam $U, V, C$ as contagens em $t$ horas de incidentes só-A, só-B e comuns, Poisson de taxas $a, b, c$, independentes.

- $N_A = U + C\sim\text{Poisson}((a+c)t)$, $N_B = V + C\sim\text{Poisson}((b+c)t)$.
- Incidentes distintos: $U + V + C\sim\text{Poisson}((a+b+c)t)$.
- $\operatorname{Cov}(N_A,N_B) = \operatorname{Var}C = ct$ (bilinearidade + independência).
- Variável $X = \alpha U + \beta V + \gamma C$: média $(\alpha a + \beta b + \gamma c)t$, variância $(\alpha^2a + \beta^2b + \gamma^2c)t$.

## 3. Como montar o problema

**Passo 1 — sistema de taxas** (inclusão–exclusão):

$$
\begin{cases}
a + c = \lambda_A\\
b + c = \lambda_B\\
a + b + c = \lambda_{\text{distintos}}
\end{cases}
\quad\Longrightarrow\quad c = \lambda_A + \lambda_B - \lambda_{\text{distintos}}.
$$

Na forma matricial:

$$
\begin{pmatrix}1&0&1\\0&1&1\\1&1&1\end{pmatrix}
\begin{pmatrix}a\\b\\c\end{pmatrix}
=
\begin{pmatrix}\lambda_A\\\lambda_B\\\lambda_{\text{dist}}\end{pmatrix}.
$$

**Passo 2 — matriz de mistura.** Escreva as contagens observadas como combinação das independentes:

$$
\begin{pmatrix}N_A\\N_B\end{pmatrix} = M\begin{pmatrix}U\\V\\C\end{pmatrix},\qquad M = \begin{pmatrix}1&0&1\\0&1&1\end{pmatrix}.
$$

**Passo 3 — matriz de covariância.** Como $U,V,C$ são independentes, $\Sigma_{UVC} = D = t\cdot\operatorname{diag}(a,b,c)$. Então

$$
\Sigma_{N} = M\,D\,M^\top.
$$

Esse é o procedimento geral: **independentes na diagonal, mistura pela matriz $M$**.

## 4. Algoritmo para a prova

1. Resolva o sistema de taxas ($c$ por inclusão–exclusão, depois $a$ e $b$).
2. Silêncio de um conjunto de alarmes: zero incidentes de **todos os tipos** que acionam algum deles.
3. Somas ponderadas: escreva em $U,V,C$; média e variância com coeficientes (variância com coeficientes ao quadrado).
4. Teste de Poisson: média $=$ variância?
5. Covariância: $M D M^\top$ ou bilinearidade direta.

## 5. Resolução comentada da questão original

**(a)** $c = 4 + 3 - 6 = 1$; $a = 3$; $b = 2$.

**(b)** Silêncio dos dois em meia hora: nenhum incidente de nenhum tipo, Poisson$(6\cdot\frac12)$ em zero: $e^{-3}$. Produto das individuais: $e^{-2}\cdot e^{-3/2} = e^{-7/2}$. Como $e^{-3}>e^{-7/2}$, os silêncios são positivamente associados: a dependência vem dos incidentes comuns.

**(c)** Total $= U + V + 2C$. Média $3t + 2t + 2t = 7t$; variância $3t + 2t + 4t = 9t$. Média $\neq$ variância: não é Poisson.

**(d)** $\operatorname{Cov}(U + C, V + C) = \operatorname{Var}C = t$. Só os incidentes comuns contribuem para as duas contagens.

Pela matriz: $MDM^\top = t\begin{pmatrix}3+1 & 1\\ 1 & 2+1\end{pmatrix} = t\begin{pmatrix}4&1\\1&3\end{pmatrix}$. A entrada fora da diagonal é a covariância.

## 6. Armadilhas

- Achar que a taxa de incidentes é $4 + 3 = 7$ (conta o comum duas vezes).
- Calcular o silêncio conjunto como produto (supõe independência que não existe).
- Variância de $2C$ como $2\operatorname{Var}C$. É $4\operatorname{Var}C$.

---

## 7. Variações

### Variação fácil

Por hora, o alarme A toca 3 vezes, o B toca 2 vezes, e ocorrem 4 incidentes distintos.

(a) Taxas dos três tipos.
(b) Probabilidade de silêncio total durante uma hora; compare com o produto.
(c) $\operatorname{Cov}(N_A(t), N_B(t))$.

### Variação média

Por hora, A toca 5 vezes, B toca 4 vezes, e ocorrem 7 incidentes distintos.

(a) Taxas dos três tipos.
(b) Correlação entre $N_A(t)$ e $N_B(t)$. Depende de $t$?
(c) Probabilidade de, em uma hora, A tocar pelo menos uma vez e B não tocar.
(d) Um toque do alarme A é escolhido. Qual é a probabilidade de B ter tocado junto?

> Pense antes: em (c), "B não toca" fixa $V = 0$ e $C = 0$. O que sobra para A?

### Variação difícil

Os dados agora vêm de probabilidades de silêncio em uma hora:

$$
\mathbb{P}(\text{A em silêncio}) = e^{-5},\quad\mathbb{P}(\text{B em silêncio}) = e^{-3},\quad\mathbb{P}(\text{ambos em silêncio}) = e^{-6}.
$$

(a) Monte e resolva o sistema para as taxas $a, b, c$.
(b) Monte a matriz $M$ e a matriz $D$, e calcule a matriz de covariância de $(N_A(t), N_B(t))$ como $MDM^\top$.
(c) Usando a matriz de (b) e o vetor $w = (1,1)$, calcule $\operatorname{Var}(N_A + N_B)$. Confira escrevendo $N_A + N_B$ em $U, V, C$.
(d) Qual é a probabilidade de o primeiro incidente após o início ser comum? E de os dois primeiros toques ouvidos (contando um toque duplo como um evento) serem ambos do tipo "só A"?

---

## 8. Resoluções das variações

### Fácil

**(a)** $c = 3 + 2 - 4 = 1$, $a = 2$, $b = 1$.
**(b)** Silêncio total: $e^{-4}$. Produto: $e^{-3}e^{-2} = e^{-5}$. O silêncio conjunto é mais provável que o produto.
**(c)** $\operatorname{Cov} = ct = t$.

### Média

**(a)** $c = 5 + 4 - 7 = 2$, $a = 3$, $b = 2$.
**(b)** $\rho = \frac{2t}{\sqrt{5t\cdot4t}} = \frac{2}{\sqrt{20}} = \frac{1}{\sqrt5}\approx0{,}447$. Não depende de $t$.
**(c)** $\{N_A\ge1, N_B = 0\} = \{V = 0, C = 0, U\ge1\}$. Independência: $e^{-2}\cdot e^{-2}\cdot(1 - e^{-3}) = e^{-4}(1 - e^{-3})\approx0{,}0174$.
**(d)** Os toques de A são superposição de "só A" (taxa 3) e "comum" (taxa 2): $\frac{2}{5}$.

### Difícil

**(a)** Silêncio de A: nenhum incidente só-A nem comum: $e^{-(a+c)} = e^{-5}$. Analogamente $b + c = 3$ e $a + b + c = 6$.

$$
\begin{pmatrix}1&0&1\\0&1&1\\1&1&1\end{pmatrix}\begin{pmatrix}a\\b\\c\end{pmatrix} = \begin{pmatrix}5\\3\\6\end{pmatrix}\ \Longrightarrow\ c = 5 + 3 - 6 = 2,\ a = 3,\ b = 1.
$$

**(b)** $M = \begin{pmatrix}1&0&1\\0&1&1\end{pmatrix}$, $D = t\begin{pmatrix}3&0&0\\0&1&0\\0&0&2\end{pmatrix}$.

$MD = t\begin{pmatrix}3&0&2\\0&1&2\end{pmatrix}$, e $MDM^\top = t\begin{pmatrix}3 + 2 & 2\\ 2 & 1 + 2\end{pmatrix} = t\begin{pmatrix}5&2\\2&3\end{pmatrix}$.

**(c)** $w^\top\Sigma w = t(5 + 2 + 2 + 3) = 12t$. Conferência: $N_A + N_B = U + V + 2C$, variância $(3 + 1 + 4\cdot2)t = 12t$. Média $8t\neq12t$: não é Poisson.
**(d)** Incidentes distintos formam Poisson(6) com tipos i.i.d.: comum com prob. $2/6 = 1/3$. Dois primeiros eventos do tipo só-A: $(3/6)^2 = 1/4$.
