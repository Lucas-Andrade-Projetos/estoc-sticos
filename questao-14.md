# Questão 14 — Duas entradas de uma biblioteca

> Leste: Poisson(12/h); oeste: Poisson(6/h); independentes. Painel registra tudo em ordem de chegada.

## 1. O que a questão cobra

- Superposição: soma de Poisson independentes é Poisson com soma das taxas.
- Corrida de exponenciais: quem chega primeiro.
- Tipos de chegadas sucessivas como sorteios i.i.d. (superposição vista como afinamento).

## 2. Teoria necessária

- $N_L + N_O\sim$ Poisson$(\lambda_L + \lambda_O)$.
- Se $X\sim\text{Exp}(a)$ e $Y\sim\text{Exp}(b)$ independentes: $\min(X,Y)\sim\text{Exp}(a+b)$ e $\mathbb{P}(Y<X) = \frac{b}{a+b}$.
- Os tipos das chegadas sucessivas do processo reunido são i.i.d., com $\mathbb{P}(\text{tipo }j) = \lambda_j/\sum\lambda_i$, e independentes dos instantes.
- Logo, número de chegadas do tipo $j$ entre as $n$ primeiras: $\text{Bin}(n, \lambda_j/\Lambda)$; número de chegadas de outros tipos antes da primeira do tipo $j$: geométrica.

## 3. Como montar o problema

**Construção equivalente** (é a chave para a parte (c)):
1. Gere um único Poisson de taxa $\Lambda = 18$.
2. Marque cada ponto como "leste" com prob. $12/18 = 2/3$ e "oeste" com prob. $1/3$, independentemente.
3. Pelo afinamento, os marcados formam Poisson(12) e Poisson(6) independentes: exatamente o modelo do enunciado.

Assim, qualquer pergunta sobre a **sequência de portas** vira pergunta sobre moedas i.i.d. com $p = 2/3$ (leste).

| Pergunta | Ferramenta |
|---|---|
| contagem total em um intervalo | Poisson($\Lambda\cdot$duração) |
| tempo até o primeiro registro | Exp($\Lambda$) |
| porta do primeiro | $\lambda_j/\Lambda$ |
| portas dos $n$ primeiros | sequência de moedas i.i.d. |
| tempo até ambas as portas terem pelo menos uma entrada | máximo de exponenciais |

## 4. Algoritmo para a prova

1. Taxas na unidade certa; $\Lambda = \sum\lambda_j$.
2. Contagens: Poisson($\Lambda t$).
3. Primeiro evento: Exp($\Lambda$), tipo com prob. $\lambda_j/\Lambda$.
4. Ordem dos tipos: moedas i.i.d.; liste as sequências favoráveis e some.
5. Para máximo de exponenciais: $\mathbb{E}\max(X,Y) = \mathbb{E}X + \mathbb{E}Y - \mathbb{E}\min(X,Y)$.

## 5. Resolução comentada da questão original

**(a)** $\Lambda = 18$/h; 10 min $= 1/6$ h. Poisson(3).

**(b)** Exp(18) (média $1/18$ h $\approx$ 3,3 min). Oeste primeiro: $6/18 = 1/3$.

**(c)** Pela construção equivalente, as portas sucessivas são i.i.d. com leste $2/3$, oeste $1/3$. Diferentes: LO ou OL: $2\cdot\frac23\cdot\frac13 = \frac49$.

## 6. Armadilhas

- Somar as probabilidades de cada porta em vez das taxas.
- Achar que, depois de um leitor do leste, o próximo "tende" a ser do oeste. As portas sucessivas são independentes.
- Na parte (c), não justificar a independência das portas sucessivas (o enunciado pede).

---

## 7. Variações

### Variação fácil

Duas filas recebem clientes segundo Poisson independentes de taxas 2 e 3 por hora.

(a) Lei do total de clientes em 30 minutos.
(b) Lei do tempo até o primeiro cliente e probabilidade de ele ser da segunda fila.
(c) Probabilidade de os dois primeiros clientes serem da segunda fila.

### Variação média

Biblioteca da questão original (12 e 6 por hora).

(a) Probabilidade de os três primeiros leitores entrarem pelo leste.
(b) Entre os 5 primeiros leitores, qual é a lei do número que entra pelo oeste? Calcule a probabilidade de exatamente 2.
(c) Quantos leitores do leste entram, em média, antes do primeiro do oeste?

### Variação difícil

Biblioteca da questão original.

(a) Probabilidade de a porta leste receber 2 leitores antes de a oeste receber o primeiro.
(b) Probabilidade de, nos primeiros 10 minutos, entrarem exatamente 3 leitores e todos pelo leste. Calcule de dois jeitos: pelas portas separadas e pela superposição com marcas.
(c) Seja $W$ o instante em que **ambas** as portas já receberam pelo menos um leitor. Calcule $\mathbb{P}(W\le t)$ e $\mathbb{E}W$.

> Pense antes: em (c), $W = \max(X_L, X_O)$, com $X_L$ e $X_O$ os primeiros tempos de cada porta.

---

## 8. Resoluções das variações

### Fácil

**(a)** $\Lambda = 5$/h, 30 min $= 1/2$ h: Poisson(2,5).
**(b)** Exp(5); segunda fila: $3/5$.
**(c)** $(3/5)^2 = 9/25$.

### Média

**(a)** $(2/3)^3 = 8/27$.
**(b)** $\text{Bin}(5, 1/3)$. $\binom52\left(\frac13\right)^2\left(\frac23\right)^3 = 10\cdot\frac19\cdot\frac8{27} = \frac{80}{243}$.
**(c)** Número de "leste" antes do primeiro "oeste": $\mathbb{P}(=k) = \left(\frac23\right)^k\frac13$, média $\frac{2/3}{1/3} = 2$.

### Difícil

**(a)** As duas primeiras marcas da sequência devem ser leste: $(2/3)^2 = 4/9$.
**(b)** Separadas: $\mathbb{P}(N_L = 3)\mathbb{P}(N_O = 0)$ com parâmetros 2 e 1: $e^{-2}\frac{8}{6}\cdot e^{-1} = \frac43e^{-3}$.
Superposição: $\mathbb{P}(N = 3)\cdot\left(\frac23\right)^3 = e^{-3}\frac{27}{6}\cdot\frac{8}{27} = \frac43e^{-3}$. Coincide.
**(c)** $\mathbb{P}(W\le t) = \mathbb{P}(X_L\le t)\mathbb{P}(X_O\le t) = (1 - e^{-12t})(1 - e^{-6t})$.
$\mathbb{E}W = \mathbb{E}X_L + \mathbb{E}X_O - \mathbb{E}\min = \frac1{12} + \frac16 - \frac1{18} = \frac{3 + 6 - 2}{36} = \frac{7}{36}$ h $\approx$ 11,7 min.
