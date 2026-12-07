# Questão 8 — Falhas raras em um lote

> 100 peças com falha 0,01 e 50 peças com falha 0,02, independentes. $S$ = número de defeituosas.

## 1. O que a questão cobra

- Escrever $S$ como soma de Bernoullis com probabilidades **diferentes**.
- Aproximar por Poisson com $\lambda = \sum p_i$.
- Usar a desigualdade de Le Cam para dar um intervalo garantido.

## 2. Teoria necessária

$S = \sum_{i=1}^n X_i$, $X_i\sim\text{Bernoulli}(p_i)$ independentes. Com $\lambda = \sum p_i$ e $Y\sim\text{Poisson}(\lambda)$:

$$
\big|\mathbb{P}(S\in A) - \mathbb{P}(Y\in A)\big|\le\sum_{i=1}^n p_i^2\quad\text{para todo } A.
$$

- A cota é pequena quando todos os $p_i$ são pequenos.
- Note: $\sum p_i^2\le(\max p_i)\sum p_i = \lambda\max p_i$.
- $\mathbb{E}S = \lambda$, mas $\operatorname{Var}S = \sum p_i(1-p_i) = \lambda - \sum p_i^2$. A diferença de variância é exatamente a soma de Le Cam.

## 3. Como montar o problema

Organize os grupos numa tabela:

| Grupo | quantidade $n_g$ | $p_g$ | contribuição a $\lambda$: $n_gp_g$ | contribuição a Le Cam: $n_gp_g^2$ |
|---|---|---|---|---|
| 1 | 100 | 0,01 | 1 | 0,01 |
| 2 | 50 | 0,02 | 1 | 0,02 |
| **Total** | | | $\lambda = 2$ | $0{,}03$ |

Depois:
1. Escreva o evento pedido em termos de $S$ (ex.: rejeição $= \{S\ge2\}$).
2. Calcule a probabilidade para $Y$ (use complementar se for "pelo menos").
3. Intervalo: aproximação $\pm$ cota de Le Cam (corte em $[0,1]$ se necessário).

## 4. Algoritmo para a prova

1. Tabela de grupos: $\lambda$ e $\sum p_i^2$.
2. Probabilidade exata (se pedida): produto para $\mathbb{P}(S=0) = \prod(1-p_i)$.
3. Aproximação: $\mathbb{P}(Y\in A)$, com $Y\sim\text{Poisson}(\lambda)$.
4. Intervalo: $[\mathbb{P}(Y\in A) - \varepsilon,\ \mathbb{P}(Y\in A)+\varepsilon]$, $\varepsilon = \sum p_i^2$.

## 5. Resolução comentada da questão original

**(a)** $\mathbb{E}S = 100(0{,}01) + 50(0{,}02) = 2$. $\mathbb{P}(S = 0) = (0{,}99)^{100}(0{,}98)^{50}$.

**(b)** $\mathbb{P}(S\ge2)\approx\mathbb{P}(Y\ge2) = 1 - e^{-2} - 2e^{-2} = 1 - 3e^{-2}\approx0{,}594$.

**(c)** $\varepsilon = 100(0{,}01)^2 + 50(0{,}02)^2 = 0{,}01 + 0{,}02 = 0{,}03$. Logo $\mathbb{P}(S\ge2)\in[1 - 3e^{-2} - 0{,}03,\ 1-3e^{-2}+0{,}03]\approx[0{,}564;\ 0{,}624]$.

## 6. Armadilhas

- Usar $\lambda = np$ com um $p$ "médio" e esquecer que os grupos têm $p$ diferentes. Some as contribuições.
- Usar $\sum p_i$ em vez de $\sum p_i^2$ na cota.
- Esquecer o termo $k = 1$ ao calcular "pelo menos dois".

---

## 7. Variações

### Variação fácil

Um lote de 200 peças, cada uma defeituosa com probabilidade $0{,}005$, independentes.

(a) Calcule $\lambda$ e a probabilidade exata de nenhum defeito.
(b) Aproxime essa probabilidade por Poisson.
(c) Qual é a cota de Le Cam? A diferença real entre (a) e (b) respeita a cota?

### Variação média

Uma transmissão envia 1000 bits do tipo A (erro $0{,}001$) e 500 bits do tipo B (erro $0{,}004$), independentes. A transmissão é aceita se houver no máximo um erro.

(a) Monte a tabela de grupos e calcule $\lambda$ e a cota de Le Cam.
(b) Aproxime a probabilidade de aceitação.
(c) Dê o intervalo garantido. Pode-se afirmar com certeza que a aceitação tem probabilidade menor que $0{,}25$?

### Variação difícil

Um lote tem 300 peças com falha $0{,}01$ e 100 peças com falha $0{,}03$. O lote é aprovado com no máximo três defeitos.

(a) Calcule $\lambda$ e a cota de Le Cam. Qual grupo contribui mais para a cota? Por quê, se ele tem menos peças?
(b) Aproxime a probabilidade de reprovação e dê o intervalo garantido.
(c) Pode-se garantir que a reprovação ocorre com probabilidade pelo menos $0{,}7$? E pelo menos $0{,}8$?
(d) Compare $\operatorname{Var}S$ com a variância da Poisson aproximante.

---

## 8. Resoluções das variações

### Fácil

**(a)** $\lambda = 1$. $\mathbb{P}(S=0) = 0{,}995^{200}\approx0{,}3670$.
**(b)** $e^{-1}\approx0{,}3679$.
**(c)** $\varepsilon = 200(0{,}005)^2 = 0{,}005$. Diferença real $\approx0{,}0009\le0{,}005$. A cota é conservadora.

### Média

**(a)**

| Grupo | $n_g$ | $p_g$ | $n_gp_g$ | $n_gp_g^2$ |
|---|---|---|---|---|
| A | 1000 | 0,001 | 1 | 0,001 |
| B | 500 | 0,004 | 2 | 0,008 |
| Total | | | 3 | 0,009 |

**(b)** $\mathbb{P}(S\le1)\approx e^{-3}(1+3) = 4e^{-3}\approx0{,}1991$.
**(c)** $[0{,}1901;\ 0{,}2081]$. Sim: o extremo superior é menor que $0{,}25$, então é garantido.

### Difícil

**(a)** $\lambda = 300(0{,}01) + 100(0{,}03) = 3 + 3 = 6$. $\varepsilon = 300(0{,}0001) + 100(0{,}0009) = 0{,}03 + 0{,}09 = 0{,}12$. O grupo 2 contribui $0{,}09$: a cota depende de $p^2$, e $p = 0{,}03$ ao quadrado pesa 9 vezes mais que $0{,}01$ ao quadrado, mais do que compensa ter um terço das peças.
**(b)** $\mathbb{P}(S\ge4)\approx1 - e^{-6}\left(1 + 6 + 18 + 36\right) = 1 - 61e^{-6}\approx0{,}8488$. Intervalo: $[0{,}7288;\ 0{,}9688]$.
**(c)** $0{,}7$: sim, garantido ($0{,}7288>0{,}7$). $0{,}8$: não se pode garantir só com Le Cam, pois o extremo inferior é $0{,}7288$.
**(d)** $\operatorname{Var}S = \lambda - \sum p_i^2 = 6 - 0{,}12 = 5{,}88$, contra $6$ da Poisson. A Poisson superestima a variância exatamente pela soma de Le Cam.
