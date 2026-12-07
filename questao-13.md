# Questão 13 — Duas maneiras de selecionar mensagens

> Poisson de taxa 9 por minuto. Filtro A: conserva cada mensagem com prob. 1/3, independentemente. Filtro B: conserva a 3ª, 6ª, 9ª, ...

## 1. O que a questão cobra

- Teorema do afinamento: taxas $\lambda p$ e $\lambda(1-p)$, processos **independentes**.
- Reconhecer quando a hipótese do afinamento falha (seleção determinística).
- Comparar distribuições de tempos de espera (exponencial vs. gama).

## 2. Teoria necessária

**Afinamento**: se cada ponto de um Poisson($\lambda$) é conservado com probabilidade $p$, **independentemente dos outros e dos instantes**, então
- conservados: Poisson($\lambda p$);
- descartados: Poisson($\lambda(1-p)$);
- os dois processos são independentes.

Consequências:
- $\mathbb{P}(\text{conservadas} = a,\ \text{descartadas} = b) = \mathbb{P}(\text{Poisson}(\lambda p t) = a)\cdot\mathbb{P}(\text{Poisson}(\lambda(1-p)t) = b)$.
- Dado o total $N(t) = n$, conservadas $\sim\text{Bin}(n,p)$ (e aí **não** são independentes das descartadas, porque a soma está fixa).

**Seleção a cada $k$**: o tempo entre conservadas é soma de $k$ exponenciais: Gama$(k,\lambda)$. Não é exponencial, logo não é Poisson.

## 3. Como montar o problema

Para cada filtro, preencha:

| | Filtro A (aleatório) | Filtro B (a cada 3) |
|---|---|---|
| regra | moeda independente com $p = 1/3$ | determinística |
| taxa de conservadas | $9\cdot\frac13 = 3$ | média $9/3 = 3$ |
| tempo entre conservadas | Exp(3) | Gama(3, 9) |
| média do tempo | $1/3$ | $3/9 = 1/3$ |
| variância do tempo | $1/9$ | $3/81 = 1/27$ |
| é Poisson? | sim | não |

As médias coincidem; as variâncias não. B é **mais regular** (menos variável) que um Poisson.

## 4. Algoritmo para a prova

1. Verifique a hipótese: a decisão sobre cada ponto é independente de tudo, com a mesma probabilidade? Se sim, afinamento.
2. Taxas: $\lambda p$ e $\lambda(1-p)$.
3. Probabilidade conjunta: produto das Poisson (independência).
4. Se houver condicionamento no total: binomial.
5. Se a seleção for determinística ou dependente: calcule a lei do tempo entre selecionados diretamente (soma de exponenciais) e mostre que não é exponencial.

## 5. Resolução comentada da questão original

**(a)** Conservadas: Poisson(3); descartadas: Poisson(6); independentes. $\mathbb{P} = e^{-3}\frac{3^2}{2!}\cdot e^{-6}\frac{6^4}{4!} = \frac92e^{-3}\cdot54e^{-6} = 243e^{-9}$.

**(b)** A: Exp(3). B: soma de três Exp(9) independentes, Gama(3,9). Médias: $1/3$ minuto nos dois.

**(c)** Em A, as decisões são independentes entre si e dos instantes, com a mesma probabilidade. Em B, conservar uma mensagem obriga a descartar as duas seguintes: as decisões são dependentes. O tempo gama de (b) mostra que B não é Poisson.

## 6. Armadilhas

- Concluir "mesma taxa média, então mesmo processo".
- Calcular a probabilidade conjunta de (a) como $\binom{6}{2}(1/3)^2(2/3)^4$: isso é a probabilidade **condicional** ao total ser 6, falta multiplicar por $\mathbb{P}(N(1) = 6)$. (Confira: $e^{-9}\frac{9^6}{720}\cdot\binom62\frac{2^4}{3^6} = 243e^{-9}$.)

---

## 7. Variações

### Variação fácil

Poisson de taxa 10 por minuto; cada mensagem é conservada com probabilidade $0{,}3$, independentemente.

(a) Taxas dos processos de conservadas e descartadas.
(b) Probabilidade de, em um minuto, haver exatamente 1 conservada e nenhuma descartada.
(c) Probabilidade de não haver conservadas em 30 segundos.

### Variação média

Filtro A da questão original (taxa 9, $p = 1/3$).

(a) Sabendo que chegaram 6 mensagens no primeiro minuto, qual é a probabilidade de exatamente 2 terem sido conservadas?
(b) Compare com a probabilidade incondicional de 2 conservadas no minuto. Por que são diferentes?
(c) Qual é a probabilidade de a primeira mensagem conservada ser a $k$-ésima a chegar?
(d) Condicionalmente a $N(1) = 6$, as contagens de conservadas e descartadas são independentes? E incondicionalmente?

### Variação difícil

Taxa 9 por minuto.

(a) Para o filtro B, calcule $\mathbb{P}(\text{nenhuma conservada no primeiro minuto})$. Compare com o valor que um Poisson(3) daria.
(b) Calcule as variâncias dos tempos entre conservadas em A e B. Qual fluxo é mais regular?
(c) Aplica-se o filtro A e depois, às conservadas, um segundo filtro independente que conserva com probabilidade $1/2$. Qual é o processo final? Justifique em uma linha.
(d) Filtro C: conserva uma mensagem só se a anterior foi descartada pelo filtro A. Por que o teorema do afinamento não se aplica diretamente a C?

---

## 8. Resoluções das variações

### Fácil

**(a)** Conservadas: 3/min; descartadas: 7/min.
**(b)** $3e^{-3}\cdot e^{-7} = 3e^{-10}$.
**(c)** Conservadas em 0,5 min: Poisson(1,5). $e^{-1{,}5}\approx0{,}223$.

### Média

**(a)** $\text{Bin}(6,1/3)$: $\binom62\left(\frac13\right)^2\left(\frac23\right)^4 = 15\cdot\frac19\cdot\frac{16}{81} = \frac{240}{729} = \frac{80}{243}\approx0{,}329$.
**(b)** Incondicional: Poisson(3) em 2: $\frac92e^{-3}\approx0{,}224$. Com a condição, o total está fixo em 6 e só a escolha das conservadas é aleatória (binomial). Sem condição, o próprio total é aleatório (Poisson(9)), e a probabilidade de 2 conservadas é a média das binomiais sobre todos os totais possíveis.
**(c)** Cada mensagem é uma moeda independente: geométrica, $\left(\frac23\right)^{k-1}\frac13$.
**(d)** Condicionalmente: não (conservadas $= 6 -$ descartadas). Incondicionalmente: sim, pelo teorema do afinamento.

### Difícil

**(a)** No filtro B, nenhuma conservada no primeiro minuto $\iff$ chegaram no máximo 2 mensagens. $\mathbb{P}(N(1)\le2) = e^{-9}(1 + 9 + 40{,}5) = 50{,}5e^{-9}\approx0{,}0062$. Um Poisson(3) daria $e^{-3}\approx0{,}0498$, cerca de oito vezes mais.
**(b)** A: $\operatorname{Var}\text{Exp}(3) = 1/9$. B: $\operatorname{Var}\text{Gama}(3,9) = 3/81 = 1/27$. B é mais regular.
**(c)** Cada mensagem original é conservada no fim com probabilidade $\frac13\cdot\frac12 = \frac16$, independentemente: Poisson$(9/6) = $ Poisson$(1{,}5)$.
**(d)** A decisão de C sobre uma mensagem depende da decisão sobre a mensagem anterior: as decisões não são independentes entre si, que é exatamente a hipótese do teorema.
