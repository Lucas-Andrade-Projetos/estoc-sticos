# Questão 7 — O caso crítico e a descendência determinística

> $Z_0 = 4$. Modelo A: $\xi\equiv1$. Modelo B: $\mathbb{P}(\xi = 0) = 3/5$, $\mathbb{P}(\xi=2) = \mathbb{P}(\xi=3) = 1/5$.

## 1. O que a questão cobra

- No caso crítico ($m=1$), a extinção é certa, **exceto** quando $\xi\equiv1$.
- Fatoração de $f(s) - s$ com raiz dupla em $s = 1$.
- Média constante não significa população estável.

## 2. Teoria necessária

- Teorema: se $\mathbb{P}(\xi = 1)<1$, então $q = 1\iff m\le1$.
- No caso crítico não degenerado, $s=1$ é raiz **dupla** de $f(s) - s$ (pois $f(1) - 1 = 0$ e $f'(1) - 1 = 0$). Fatore $(s-1)^2$.
- Se $\xi\equiv1$: $f(s) = s$, todo ponto é fixo, a menor raiz é 0, e $q = 0$.
- No caso crítico, $\operatorname{Var}Z_n = n\sigma^2\to\infty$ (com $Z_0 = 1$): a média fica parada, a dispersão explode.

## 3. Como montar o problema

Para cada modelo, monte a mesma ficha:

| | A | B |
|---|---|---|
| lei | $p_1 = 1$ | $p_0 = 3/5$, $p_2 = p_3 = 1/5$ |
| $f(s)$ | $s$ | $\frac35 + \frac{s^2}5 + \frac{s^3}5$ |
| $m$ | 1 | $\frac25+\frac35 = 1$ |
| pontos fixos | todo $[0,1]$ | só $s = 1$ |
| $q$ | 0 | 1 |

**Fatoração com raiz dupla** (algoritmo):
1. Escreva $f(s) - s$ com coeficientes inteiros.
2. Divida por $(s-1)$ (Ruffini).
3. Divida o quociente por $(s-1)$ de novo. Se o caso é crítico, o resto será zero de novo.
4. Analise o fator restante em $[0,1]$.

## 4. Algoritmo para a prova

1. Calcule $m$. Se $m=1$, verifique se $\xi\equiv1$.
2. Se $\xi\equiv1$: $Z_n = Z_0$ sempre, $q = 0$.
3. Senão: $q = 1$. Se o enunciado pedir, fatore $(s-1)^2$ e mostre que o fator restante não tem raiz em $[0,1)$.
4. Com $k$ ancestrais: $q^k$.

## 5. Resolução comentada da questão original

**(a)** A: $m_A = 1$, $f_A(s) = s$. B: $m_B = 2\cdot\frac15+3\cdot\frac15 = 1$, $f_B(s) = \frac35 + \frac{s^2}5 + \frac{s^3}5$.

**(b)** A: cada indivíduo tem exatamente um filho, $Z_n = 4$ para todo $n$, extinção impossível. $f_A(s) = s$ para todo $s$: a menor solução em $[0,1]$ é $0$.

**(c)** $f_B(s) - s = \frac{s^3 + s^2 - 5s + 3}{5}$. Ruffini com 1: $1,1,-5,3\to1,2,-3,0$; de novo: $1,2,-3\to1,3,0$. Logo $\frac{(s-1)^2(s+3)}{5}$. Único ponto fixo em $[0,1]$: $1$. $q = 1$ e, com quatro indivíduos, $1^4 = 1$.

**(d)** $\mathbb{E}Z_n = 4$ nos dois. Em A a população é constante; em B ela se extingue quase certamente. Por isso o teorema exige excluir $\xi\equiv1$.

## 6. Armadilhas

- Dizer "crítico, então a população fica estável". Errado: crítico não degenerado morre com certeza.
- Esquecer o caso degenerado ao enunciar o teorema.
- Parar a fatoração no primeiro $(s-1)$ e tentar achar raízes do quadrático sem perceber que 1 é raiz de novo.

---

## 7. Variações

### Variação fácil

Cada indivíduo tem 0 ou 2 filhos, com probabilidade $1/2$ cada. $Z_0 = 3$.

(a) Calcule $m$ e $f$.
(b) Fatore $f(s) - s$ e conclua $q$.
(c) Qual é $\mathbb{E}Z_{10}$? E a probabilidade de extinção da população?

### Variação média

Considere uma lei geral em $\{0,1,2\}$: $p_0 = a$, $p_1 = b$, $p_2 = c$.

(a) Escreva as duas equações que $a,b,c$ satisfazem se o processo é crítico. Conclua que $a = c$.
(b) Mostre que, nesse caso, $f(s) - s = c(s-1)^2$.
(c) Conclua: se $c>0$, $q = 1$. O que acontece se $c = 0$?

> Pense antes: se uma lei em $\{0,1,2\}$ tem média 1, quanto "falta" para 1 em quem tem 0 filhos deve ser compensado por quem tem 2.

### Variação difícil

Lei: $p_0 = 1/2$, $p_1 = 1/4$, $p_3 = 1/4$, $Z_0 = 1$.

(a) Verifique que é crítico e fatore $f(s) - s$.
(b) Calcule $q_1$ e $q_2$. A convergência para $q = 1$ parece rápida?
(c) Calcule $\sigma^2$ e $\operatorname{Var}Z_n$.
(d) Mostre que $\mathbb{E}[Z_n\mid Z_n>0] = \dfrac{1}{\mathbb{P}(Z_n>0)}$ e explique por que isso tende a infinito. Interprete junto com (c).

> Pense antes: $\mathbb{E}Z_n = \mathbb{E}[Z_n\mathbf{1}_{\{Z_n>0\}}]$.

---

## 8. Resoluções das variações

### Fácil

**(a)** $m = 1$, $f(s) = \frac12 + \frac{s^2}2$.
**(b)** $f(s) - s = \frac{s^2 - 2s + 1}{2} = \frac{(s-1)^2}{2}$. Única raiz: $1$, $q = 1$.
**(c)** $\mathbb{E}Z_{10} = 3\cdot1^{10} = 3$. Extinção: $1^3 = 1$. Média constante e extinção certa convivem.

### Média

**(a)** $a+b+c = 1$ e $b + 2c = 1$. Subtraindo: $a - c = 0$.
**(b)** $f(s) - s = a + (b-1)s + cs^2$. Com $a = c$ e $b - 1 = -2c$: $c - 2cs + cs^2 = c(s-1)^2$.
**(c)** Se $c>0$, a única raiz é 1: $q = 1$. Se $c = 0$, então $a = 0$, $b = 1$: $\xi\equiv1$, $f(s) - s\equiv0$, $q = 0$.

### Difícil

**(a)** $m = \frac14 + \frac34 = 1$. $f(s) - s = \frac12 - \frac34s + \frac{s^3}{4} = \frac{s^3 - 3s + 2}{4}$. Ruffini: $1,0,-3,2\to1,1,-2,0$; de novo: $1,1,-2\to1,2,0$. Logo $\frac{(s-1)^2(s+2)}{4}$. $q = 1$.

**(b)** $q_1 = \frac12$. $q_2 = f(1/2) = \frac12 + \frac18 + \frac1{32} = \frac{21}{32}\approx0{,}656$. A convergência é lenta: no caso crítico, $1 - q_n$ decai como $\frac{2}{n\sigma^2}$ (não geometricamente).

**(c)** $\mathbb{E}\xi^2 = \frac14 + 9\cdot\frac14 = \frac52$, $\sigma^2 = \frac52 - 1 = \frac32$. $\operatorname{Var}Z_n = n\sigma^2 = \frac{3n}{2}$.

**(d)** $1 = \mathbb{E}Z_n = \mathbb{E}[Z_n\mid Z_n>0]\,\mathbb{P}(Z_n>0)$. Logo $\mathbb{E}[Z_n\mid Z_n>0] = 1/\mathbb{P}(Z_n>0)$. Como $\mathbb{P}(Z_n>0) = 1-q_n\to0$, a média condicional explode. Interpretação: quase todas as trajetórias morrem; as poucas que sobrevivem são enormes, e isso mantém a média em 1 e faz a variância crescer.
