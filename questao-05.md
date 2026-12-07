# Questão 5 — Duas oportunidades de deixar descendentes

> $\xi\sim\text{Binomial}(2, 2/3)$, $Z_0 = 1$.

## 1. O que a questão cobra

- Montar a lei e a geradora a partir de uma descrição verbal.
- Resolver $f(s) = s$ e escolher a raiz certa.
- Entender que $m>1$ dá sobrevivência **possível**, não garantida.

## 2. Teoria necessária

- $q$ = menor raiz de $f(s) = s$ em $[0,1]$.
- **Por que a menor**: $q_n = f_n(0)$ começa em $0$ e cresce. Se $r$ é qualquer raiz em $[0,1]$, como $f$ é crescente, $q_0 = 0\le r \Rightarrow q_1 = f(0)\le f(r) = r \Rightarrow \dots \Rightarrow q_n\le r$ para todo $n$. Logo $q = \lim q_n\le r$: o limite nunca ultrapassa nenhuma raiz, então é a menor.
- $s = 1$ é sempre raiz. Divida $f(s) - s$ por $(s-1)$.
- Se $m>1$, existe exatamente uma raiz em $[0,1)$, e ela é $q$.

## 3. Como montar o problema

| Enunciado | Matemática |
|---|---|
| "duas oportunidades independentes, cada uma com prob. 2/3" | $\xi\sim\text{Bin}(2,2/3)$ |
| lei | $p_0 = (1/3)^2$, $p_1 = 2\cdot\frac23\cdot\frac13$, $p_2 = (2/3)^2$ |
| geradora | $f(s) = (1/3 + 2s/3)^2$ |

Para resolver $f(s) = s$:
1. Multiplique tudo pelo denominador comum para ter coeficientes inteiros.
2. Passe tudo para um lado: polinômio $= 0$.
3. Fatore $(s-1)$ (Briot–Ruffini ou divisão).
4. Resolva o que sobrou (quadrática: Bhaskara).
5. Selecione a menor raiz em $[0,1]$.

## 4. Algoritmo para a prova

1. Lei, $f$, $m$.
2. Se $m \le 1$ e $p_1<1$: $q = 1$, acabou.
3. Se $m>1$: $f(s) - s = (s-1)\,g(s)$; resolva $g(s) = 0$; $q$ = raiz em $[0,1)$.
4. Sobrevivência: $1-q$. Extinção até a geração $n$: itere $f$ a partir de 0.

## 5. Resolução comentada da questão original

**(a)** $(p_0,p_1,p_2) = (1/9, 4/9, 4/9)$, $f(s) = \left(\frac13 + \frac23s\right)^2$, $m = 2\cdot\frac23 = \frac43$.

**(b)** $f(s) - s = \frac{1 + 4s + 4s^2}{9} - s = \frac{4s^2 - 5s + 1}{9} = \frac{(4s-1)(s-1)}{9}$. Raízes: $1/4$ e $1$. Menor: $q = 1/4$.

**(c)** Sobrevivência: $3/4$. Extinção até a geração 2: $f(f(0)) = f(1/9) = \left(\frac13 + \frac{2}{27}\right)^2 = \left(\frac{11}{27}\right)^2 = \frac{121}{729}$. Com $m>1$ ainda há probabilidade $1/4$ de extinção: por exemplo, o ancestral pode não ter filhos ($1/9$).

## 6. Armadilhas

- Responder $q = 1$ porque "1 é raiz". A raiz certa é a **menor**.
- Esquecer de checar se a raiz está em $[0,1]$ (raízes negativas ou maiores que 1 não servem).
- Errar a lei: $p_1 = 2\cdot\frac23\cdot\frac13$, não $\frac23\cdot\frac13$.

---

## 7. Variações

### Variação fácil

Cada indivíduo tem 0 filhos com probabilidade $1/4$ e 2 filhos com probabilidade $3/4$. $Z_0 = 1$.

(a) Calcule $f$ e $m$.
(b) Encontre $q$.
(c) Qual é a probabilidade de sobrevivência?

### Variação média

Cada indivíduo tem três oportunidades independentes de ter um filho, cada uma com sucesso $1/2$.

(a) Escreva a lei de $\xi$, $f$ e $m$.
(b) Resolva $f(s) = s$. (Dica: o polinômio é cúbico; fatore $(s-1)$.)
(c) Dê $q$ exato e aproximado.

### Variação difícil

(a) Lei $p_0 = 1/6$, $p_1 = 1/2$, $p_3 = 1/3$. Calcule $m$ e $q$.
(b) Família paramétrica: $p_0 = p$, $p_2 = 1 - p$, $0<p<1$. Encontre $q$ em função de $p$ e determine para quais $p$ a sobrevivência tem probabilidade positiva. Relacione com o valor de $m$.
(c) Na família de (b), esboce $q(p)$ para $p\in(0,1)$. A função é contínua em $p = 1/2$?

> Pense antes: em (b), $f(s) - s$ é quadrático e já sabemos uma raiz.

---

## 8. Resoluções das variações

### Fácil

**(a)** $f(s) = \frac14 + \frac34s^2$, $m = 2\cdot\frac34 = \frac32$.
**(b)** $\frac34s^2 - s + \frac14 = 0 \iff 3s^2 - 4s + 1 = 0 \iff (3s-1)(s-1) = 0$. $q = 1/3$.
**(c)** $2/3$.

### Média

**(a)** $\xi\sim\text{Bin}(3,1/2)$: $p = (1/8, 3/8, 3/8, 1/8)$. $f(s) = \left(\frac{1+s}{2}\right)^3$, $m = 3/2$.
**(b)** $(1+s)^3 = 8s \iff s^3 + 3s^2 + 3s + 1 - 8s = 0 \iff s^3 + 3s^2 - 5s + 1 = 0$.
Briot–Ruffini com raiz 1: coeficientes $1,\ 3,\ -5,\ 1 \to 1,\ 4,\ -1,\ 0$. Logo $(s-1)(s^2 + 4s - 1) = 0$.
$s^2 + 4s - 1 = 0 \Rightarrow s = -2\pm\sqrt5$.
**(c)** Raízes: $-2-\sqrt5$ (negativa), $-2+\sqrt5\approx 0{,}236$, $1$. $q = \sqrt5 - 2\approx 0{,}236$.

### Difícil

**(a)** $m = \frac12 + 3\cdot\frac13 = \frac32$. $f(s) - s = \frac16 - \frac s2 + \frac{s^3}{3} = \frac{2s^3 - 3s + 1}{6}$.
Ruffini com raiz 1: $2,\ 0,\ -3,\ 1\to 2,\ 2,\ -1,\ 0$. Logo $(s-1)(2s^2 + 2s - 1)$. Raízes de $2s^2+2s-1$: $s = \frac{-1\pm\sqrt3}{2}$. Em $[0,1)$: $q = \frac{\sqrt3 - 1}{2}\approx 0{,}366$.

**(b)** $f(s) = p + (1-p)s^2$. $f(s) - s = (1-p)s^2 - s + p = \big((1-p)s - p\big)(s - 1)$. Raízes: $1$ e $\frac{p}{1-p}$.
- Se $p<1/2$: $\frac{p}{1-p}<1$, então $q = \frac{p}{1-p}$ e a sobrevivência é positiva.
- Se $p\ge1/2$: $\frac{p}{1-p}\ge1$, a menor raiz em $[0,1]$ é 1, $q = 1$.
$m = 2(1-p) > 1 \iff p < 1/2$. É exatamente o teorema: sobrevivência positiva $\iff m>1$.

**(c)** $q(p) = \frac{p}{1-p}$ para $p<1/2$ (cresce de 0 até 1) e $q(p) = 1$ para $p\ge1/2$. Em $p = 1/2$: $\frac{1/2}{1/2} = 1$, contínua. A transição para extinção certa é contínua no ponto crítico.
