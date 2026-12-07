# Lista 3 — Galton–Watson e Processos de Poisson

Material de estudo para a Lista 3 de Introdução aos Processos Estocásticos (UFABC 2026.3).

Cada questão da lista tem um arquivo próprio com:

1. **O que a questão cobra** — o conceito central que o professor quer testar.
2. **Teoria necessária** — só o que você precisa saber, com as fórmulas.
3. **Como montar o problema** — como traduzir o enunciado em objetos matemáticos (variáveis, leis, matrizes, geradoras).
4. **Algoritmo para a prova** — uma receita em passos numerados para aplicar em qualquer questão do mesmo tipo.
5. **Resolução comentada da questão original**.
6. **Armadilhas** — erros que derrubam nota.
7. **Variações** — três exercícios novos (fácil, média, difícil) com os enunciados primeiro.
8. **Resoluções das variações** — passo a passo, separadas no fim do arquivo para você tentar antes.

## Como estudar com este material

- Leia primeiro `00-fundamentos.md`. Ele reúne o formulário e os dois algoritmos gerais (ramificação e Poisson).
- Em cada questão, leia as seções 1 a 4, **feche o arquivo** e tente a questão original. Depois compare com a seção 5.
- Faça as variações sem olhar a resolução. Escreva tudo no papel, inclusive as matrizes e as geradoras: na prova não haverá ninguém montando para você.
- Quando errar, volte à seção "Armadilhas" e identifique qual foi o erro.
- O arquivo `verificacao.py` confere numericamente todas as respostas das variações (rode `python3 verificacao.py`).

## Índice

| Arquivo | Assunto | Tópico central |
|---|---|---|
| [00-fundamentos.md](00-fundamentos.md) | Formulário e algoritmos gerais | — |
| [questao-01.md](questao-01.md) | Indivíduos, gerações e o estado zero | Matriz de transição do Galton–Watson |
| [questao-02.md](questao-02.md) | Crescimento médio | $\mathbb{E}Z_n = z m^n$, variância |
| [questao-03.md](questao-03.md) | Lendo uma função geradora | Coeficientes, $f(0)$, $f'(1)$, $f(s)^k$ |
| [questao-04.md](questao-04.md) | Extinção até a geração $n$ | $q_n = f(q_{n-1})$, tempo de extinção |
| [questao-05.md](questao-05.md) | Extinção eventual | Menor raiz de $f(s)=s$ |
| [questao-06.md](questao-06.md) | Vários ancestrais | $q^k$, independência das linhagens |
| [questao-07.md](questao-07.md) | Caso crítico | $m=1$, fatoração $(s-1)^2$, caso degenerado |
| [questao-08.md](questao-08.md) | Aproximação de Poisson | Le Cam |
| [questao-09.md](questao-09.md) | Incrementos | Incrementos independentes, matriz de covariância |
| [questao-10.md](questao-10.md) | Tempos de chegada | Exponencial, gama, $\{T_k>t\}=\{N(t)<k\}$ |
| [questao-11.md](questao-11.md) | Contador de presença | Binomial de marcas, limite |
| [questao-12.md](questao-12.md) | Poisson composto | Soma aleatória, média e variância |
| [questao-13.md](questao-13.md) | Afinamento | Taxa $\lambda p$, independência |
| [questao-14.md](questao-14.md) | Superposição | Soma de taxas, corrida de exponenciais |
| [questao-15.md](questao-15.md) | Síntese: dois alarmes | Choques comuns, covariância matricial |
