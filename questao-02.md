# Questão 2 — Crescimento médio em números

> Cada indivíduo deixa 0, 1 ou 2 descendentes com probabilidades 1/2, 1/3, 1/6. $Z_0 = 6$.

## 1. O que a questão cobra

- Calcular $m = \mathbb{E}\xi$ e classificar o regime.
- **Demonstrar** $\mathbb{E}[Z_{n+1}\mid Z_n] = mZ_n$ e $\mathbb{E}Z_n = zm^n$ (cai como "mostre que").
- Interpretar corretamente a esperança: é média sobre realizações, não comportamento de cada trajetória.

## 2. Teoria necessária

- Linearidade da esperança: $\mathbb{E}\left[\sum_{i=1}^{k}\xi_i\right] = k\,m$ para $k$ fixo.
- Esperança condicional: $\mathbb{E}[X\mid Y]$ é a função $g(Y)$, onde $g(k) = \mathbb{E}[X\mid Y=k]$.
- Esperança total (torre): $\mathbb{E}X = \mathbb{E}[\mathbb{E}[X\mid Y]]$.
- Variância total: $\operatorname{Var}X = \mathbb{E}[\operatorname{Var}(X\mid Y)] + \operatorname{Var}(\mathbb{E}[X\mid Y])$.

## 3. Como montar o problema

A demonstração tem sempre o mesmo esqueleto. Decore a estrutura, não as palavras:

1. **Fixe** o valor da condição: $Z_n = k$.
2. **Escreva** $Z_{n+1}$ como soma de $k$ termos: $\xi_1+\dots+\xi_k$, independentes de $Z_n$.
3. **Linearidade**: $\mathbb{E}[Z_{n+1}\mid Z_n=k] = km$.
4. **Troque** $k$ por $Z_n$: $\mathbb{E}[Z_{n+1}\mid Z_n] = mZ_n$.
5. **Torre**: $\mathbb{E}Z_{n+1} = m\,\mathbb{E}Z_n$.
6. **Itere**: $\mathbb{E}Z_n = m^n\mathbb{E}Z_0 = zm^n$ (formalmente, indução em $n$).

## 4. Algoritmo para a prova

1. $m = \sum_k k\,p_k$ (ou $f'(1)$).
2. Classifique: $m<1$, $=1$, $>1$.
3. $\mathbb{E}Z_n = z\,m^n$.
4. Se pedirem variância: $\sigma^2 = \mathbb{E}\xi^2 - m^2$ e use a fórmula do formulário (multiplicada por $z$).
5. Se pedirem "quando a média fica abaixo de 1": resolva $zm^n < 1$ com logaritmo; lembre que $\mathbb{P}(Z_n \ge 1) \le \mathbb{E}Z_n$ (Markov).

## 5. Resolução comentada da questão original

**(a)** $m = 0\cdot\frac12 + 1\cdot\frac13 + 2\cdot\frac16 = \frac23 < 1$: subcrítico.

**(b)** Dado $Z_n = k$, $Z_{n+1} = \xi_1+\dots+\xi_k$, cada $\xi_i$ com média $m$. Pela linearidade, $\mathbb{E}[Z_{n+1}\mid Z_n = k] = km$ para todo $k$ com $\mathbb{P}(Z_n=k)>0$. Logo $\mathbb{E}[Z_{n+1}\mid Z_n] = mZ_n$. Pela esperança total, $\mathbb{E}Z_{n+1} = m\,\mathbb{E}Z_n$. Como $\mathbb{E}Z_0 = z$, por indução $\mathbb{E}Z_n = zm^n$.

**(c)** $\mathbb{E}Z_n = 6(2/3)^n$: $\mathbb{E}Z_1 = 4$, $\mathbb{E}Z_2 = 8/3$, $\mathbb{E}Z_3 = 16/9$.

**(d)** Não é problema: a esperança é uma média ponderada de valores inteiros e pode não ser inteira. E a relação entre esperanças não diz que cada trajetória diminui: os seis indivíduos podem ter dois filhos cada, e $Z_1 = 12 > 6$.

## 6. Armadilhas

- Escrever $\mathbb{E}[Z_{n+1}\mid Z_n] = m\,\mathbb{E}Z_n$. Errado: a esperança condicional é **aleatória**, depende de $Z_n$.
- Na demonstração, usar "a soma de $Z_n$ termos tem média $Z_n m$" sem condicionar: a linearidade só vale com número **fixo** de termos. Por isso se condiciona.
- Confundir "subcrítico" com "a população diminui sempre".

---

## 7. Variações

### Variação fácil

Cada indivíduo tem 0, 1 ou 3 filhos com probabilidades $0{,}2$, $0{,}5$, $0{,}3$. $Z_0 = 5$.

(a) Calcule $m$ e classifique o regime.
(b) Calcule $\mathbb{E}Z_3$.
(c) É possível que $Z_1 = 0$? Calcule essa probabilidade e comente com o regime.

### Variação média

Cada indivíduo tem 0, 1 ou 2 filhos com probabilidades $p$, $1/2$, $1/2 - p$, com $0\le p\le 1/2$.

(a) Escreva $m$ em função de $p$. Para que valores de $p$ o processo é subcrítico, crítico, supercrítico?
(b) Tome $p = 1/3$ e $Z_0 = 10$. Qual é o menor $n$ com $\mathbb{E}Z_n < 1$?
(c) Para esse $n$, use a desigualdade de Markov para limitar $\mathbb{P}(Z_n \ge 1)$. O que isso diz sobre a extinção até a geração $n$?

> Pense antes: $Z_n\ge 1$ é exatamente "a população ainda existe na geração $n$".

### Variação difícil

Volte à lei da questão original (0, 1, 2 com 1/2, 1/3, 1/6), com $Z_0 = 6$.

(a) Calcule $\sigma^2 = \operatorname{Var}\xi$.
(b) Mostre, condicionando em $Z_n$, que $\operatorname{Var}Z_{n+1} = m^2\operatorname{Var}Z_n + \sigma^2\,\mathbb{E}Z_n$.
(c) Calcule $\operatorname{Var}Z_1$ e $\operatorname{Var}Z_2$ pela recursão.
(d) Confira $\operatorname{Var}Z_2$ pela fórmula fechada do formulário.

> Pense antes: dado $Z_n = k$, $Z_{n+1}$ é soma de $k$ independentes. Qual é sua variância condicional?

---

## 8. Resoluções das variações

### Fácil

**(a)** $m = 0{,}5 + 3\cdot 0{,}3 = 1{,}4 > 1$: supercrítico.
**(b)** $\mathbb{E}Z_3 = 5\cdot 1{,}4^3 = 5\cdot 2{,}744 = 13{,}72$.
**(c)** $Z_1 = 0$ exige que os cinco não tenham filhos: $0{,}2^5 = 0{,}00032 > 0$. Supercrítico **não** impede extinção; só a torna não certa.

### Média

**(a)** $m = \frac12 + 2\left(\frac12 - p\right) = \frac32 - 2p$.
Subcrítico: $p > 1/4$. Crítico: $p = 1/4$. Supercrítico: $p < 1/4$.

**(b)** $m = \frac32 - \frac23 = \frac56$. Quer-se $10(5/6)^n < 1 \iff n > \frac{\ln 10}{\ln(6/5)} \approx \frac{2{,}3026}{0{,}1823}\approx 12{,}63$. Menor $n$: $13$.

**(c)** $\mathbb{P}(Z_{13}\ge 1)\le \mathbb{E}Z_{13} = 10(5/6)^{13}\approx 0{,}935$. Logo a probabilidade de a população já ter se extinguido na geração 13 é pelo menos $0{,}065$. A cota é fraca, mas é uma garantia rigorosa e mostra a técnica: média pequena força extinção provável.

### Difícil

**(a)** $\mathbb{E}\xi^2 = 1\cdot\frac13 + 4\cdot\frac16 = 1$, $\sigma^2 = 1 - \frac49 = \frac59$.

**(b)** Dado $Z_n = k$: $\mathbb{E}[Z_{n+1}\mid Z_n = k] = km$ e $\operatorname{Var}(Z_{n+1}\mid Z_n = k) = k\sigma^2$ (variância de soma de independentes). Logo $\mathbb{E}[Z_{n+1}\mid Z_n] = mZ_n$ e $\operatorname{Var}(Z_{n+1}\mid Z_n) = \sigma^2 Z_n$. Pela variância total:

$$
\operatorname{Var}Z_{n+1} = \mathbb{E}[\sigma^2 Z_n] + \operatorname{Var}(mZ_n) = \sigma^2\,\mathbb{E}Z_n + m^2\operatorname{Var}Z_n.
$$

**(c)** $\operatorname{Var}Z_0 = 0$, $\mathbb{E}Z_0 = 6$:
$\operatorname{Var}Z_1 = \frac49\cdot 0 + \frac59\cdot 6 = \frac{10}{3}$.
$\operatorname{Var}Z_2 = \frac49\cdot\frac{10}{3} + \frac59\cdot 4 = \frac{40}{27} + \frac{60}{27} = \frac{100}{27}$.

**(d)** Com $Z_0 = 1$: $\operatorname{Var}Z_2 = \sigma^2 m\frac{m^2-1}{m-1} = \sigma^2 m(m+1) = \frac59\cdot\frac23\cdot\frac53 = \frac{50}{81}$. Com 6 linhagens independentes: $6\cdot\frac{50}{81} = \frac{300}{81} = \frac{100}{27}$. Coincide.
