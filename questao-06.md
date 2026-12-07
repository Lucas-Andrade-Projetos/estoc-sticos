# Questão 6 — Três linhagens independentes

> Modelo da Questão 5 ($q = 1/4$), agora com $Z_0 = 3$.

## 1. O que a questão cobra

- Decompor a população em linhagens independentes.
- Distinguir "a população sobrevive" (pelo menos uma linhagem) de "todas sobrevivem".
- Justificar a independência (hipótese do modelo).

## 2. Teoria necessária

- Com $Z_0 = k$, o processo é a soma de $k$ processos independentes, cada um com $Z_0 = 1$.
- População extinta $\iff$ todas as linhagens extintas. Logo $\mathbb{P}(\text{extinção}) = q^k$.
- Número de linhagens que sobrevivem: $\text{Binomial}(k, 1-q)$.
- Se $Z_0$ for aleatório (independente da reprodução): $\mathbb{P}(\text{extinção}) = \mathbb{E}[q^{Z_0}] = G_{Z_0}(q)$.

## 3. Como montar o problema

Defina $E_i$ = "linhagem $i$ se extingue", $\mathbb{P}(E_i) = q$, independentes. Traduza cada pergunta em operações de conjuntos:

| Pergunta | Evento | Probabilidade |
|---|---|---|
| população se extingue | $E_1\cap E_2\cap E_3$ | $q^3$ |
| pelo menos uma sobrevive | complementar do anterior | $1-q^3$ |
| todas sobrevivem | $E_1^c\cap E_2^c\cap E_3^c$ | $(1-q)^3$ |
| exatamente $j$ sobrevivem | binomial | $\binom3j(1-q)^jq^{3-j}$ |

## 4. Algoritmo para a prova

1. Encontre $q$ para um ancestral.
2. Escreva o evento pedido em termos das linhagens.
3. Use independência: produto para "e", complementar para "pelo menos um".
4. Para $Z_0$ aleatório: $\mathbb{E}[q^{Z_0}]$.

## 5. Resolução comentada da questão original

**(a)** Se as três linhagens se extinguem, cada uma tem tempo de extinção finito; o maior deles é finito, e depois dele não há ninguém. Se alguma sobrevive, a população tem indivíduos sempre. A independência vem da hipótese de que as reproduções de indivíduos diferentes são independentes: linhagens de ancestrais distintos nunca compartilham indivíduos.

**(b)** $\mathbb{P}(\text{extinção}) = (1/4)^3 = 1/64$; pelo menos uma sobrevive: $63/64$.

**(c)** Todas sobrevivem: $(3/4)^3 = 27/64$. É menor que $63/64$ porque a população sobreviver exige só uma linhagem viva.

## 6. Armadilhas

- Calcular a sobrevivência da população como $(1-q)^3$.
- Esquecer de justificar a independência quando o enunciado pede.
- Somar probabilidades de eventos não disjuntos para "pelo menos uma".

---

## 7. Variações

### Variação fácil

Lei: 0 filhos com prob. $1/4$, 2 filhos com prob. $3/4$ ($q = 1/3$). $Z_0 = 2$.

(a) Probabilidade de extinção da população.
(b) Probabilidade de exatamente uma linhagem sobreviver.
(c) Probabilidade de ambas sobreviverem. Confira que (a)+(b)+(c) = 1.

### Variação média

Lei da Questão 5 ($q = 1/4$).

(a) Quantos ancestrais são necessários, no mínimo, para que a população sobreviva com probabilidade pelo menos $0{,}99$?
(b) Com esse número de ancestrais, qual é o número esperado de linhagens sobreviventes?

### Variação difícil

Lei da Questão 5 ($q = 1/4$), mas o número inicial de indivíduos é aleatório: $Z_0\sim\text{Poisson}(2)$, independente das reproduções.

(a) Calcule a probabilidade de extinção. (Dica: condicione em $Z_0$.)
(b) Dado que a população se extinguiu, qual é a lei de $Z_0$?
(c) Qual é a lei do número de linhagens que sobrevivem? E das que se extinguem? São independentes?

> Pense antes: isto é um afinamento de uma Poisson — cada ancestral é "marcado" como sobrevivente com probabilidade $1-q$.

---

## 8. Resoluções das variações

### Fácil

**(a)** $(1/3)^2 = 1/9$.
**(b)** $2\cdot\frac23\cdot\frac13 = \frac49$.
**(c)** $(2/3)^2 = 4/9$. Soma: $\frac19+\frac49+\frac49 = 1$.

### Média

**(a)** $1 - (1/4)^k\ge0{,}99 \iff 4^k\ge100$. $4^3 = 64$, $4^4 = 256$. Mínimo: $k = 4$ (sobrevivência $255/256$).
**(b)** $\text{Bin}(4, 3/4)$: média $3$.

### Difícil

**(a)** $\mathbb{P}(\text{ext}) = \sum_k \mathbb{P}(Z_0=k)q^k = \mathbb{E}[q^{Z_0}] = e^{2(q-1)} = e^{2(-3/4)} = e^{-3/2}\approx0{,}223$.

**(b)** Bayes: $\mathbb{P}(Z_0 = k\mid\text{ext}) = \frac{e^{-2}2^k/k!\cdot(1/4)^k}{e^{-3/2}} = e^{-1/2}\frac{(1/2)^k}{k!}$. Lei Poisson$(1/2)$.

**(c)** Cada ancestral é marcado "sobrevivente" (prob. $3/4$) ou "extinto" (prob. $1/4$), independentemente. Pelo afinamento de uma Poisson(2): sobreviventes $\sim$ Poisson$(3/2)$, extintas $\sim$ Poisson$(1/2)$, independentes. Confirmação de (a): população extinta $\iff$ zero sobreviventes, $e^{-3/2}$. E (b): dado zero sobreviventes, $Z_0$ = número de extintas, Poisson$(1/2)$ pela independência.
