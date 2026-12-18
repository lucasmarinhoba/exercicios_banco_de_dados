# Lista de Exercícios — Álgebra Relacional

> **Legenda de operadores:** `←` atribuição · `σ` seleção · `π` projeção · `ρ` renomeação · `⋈` junção interna · `⟕` junção externa à esquerda · `∪` união · `-` diferença · `/` divisão

---

## Questão 1 — Ator, Filme, Diretor e Estúdio

### Esquema Relacional (Tabelas)

| Tabela | Colunas |
| :--- | :--- |
| **ator** | **codigo** (PK), nomeator, nacionalidade, idade |
| **filme** | **codigo** (PK), nomefilme, diretorid (FK) |
| **participa** | **codator** (PK, FK), **codfilme** (PK, FK) |
| **diretor** | **id** (PK), nomediretor, idestudio (FK) |
| **estudio** | **codestudio** (PK), nomeestudio |

> Legenda: campos em **negrito** são chaves primárias (PK); campos com `(FK)` são chaves estrangeiras.

---

### Consultas em Álgebra Relacional

#### a) Liste os nomes dos atores com idade maior do que 30 e que participaram de filmes dirigidos por Steven Spielberg.

```text
r1 ← σ idade > 30 (ator)
r2 ← σ nomediretor = 'Steven Spielberg' (diretor)
r3 ← r2 ⋈ (r2.id = filme.diretorid) filme
r4 ← r3 ⋈ (r3.codigo = participa.codfilme) participa
r5 ← π codator (r4)
r6 ← r5 ⋈ (r5.codator = r1.codigo) r1
r7 ← π nomeator (r6)
```

---

#### b) Listar os nomes dos filmes que contam com a participação de pelo menos um ator de nacionalidade brasileira.

```text
r1 ← σ nacionalidade = 'brasileira' (ator)
r2 ← r1 ⋈ (r1.codigo = participa.codator) participa
r3 ← π codfilme (r2)
r4 ← r3 ⋈ (r3.codfilme = filme.codigo) filme
r5 ← π nomefilme (r4)
```

---

#### c) Listar os nomes dos atores que participaram de todos os filmes que foram dirigidos por Steven Spielberg.

```text
r1 ← σ nomediretor = 'Steven Spielberg' (diretor)
r2 ← r1 ⋈ (r1.id = filme.diretorid) filme
r3 ← π codigo (r2)
r4 ← ρ codfilme ← codigo (r3)
r5 ← participa / r4
r6 ← r5 ⋈ (r5.codator = ator.codigo) ator
r7 ← π nomeator (r6)
```

---

#### d) Liste os nomes dos diretores do estúdio "Warner Bros" juntamente com os nomes dos diretores do estúdio "Universal" que já dirigiram um filme que contou com a participação do ator "Al Pacino".

```text
r1 ← σ nomeestudio = 'Warner Bros' OR nomeestudio = 'Universal' (estudio)
r2 ← r1 ⋈ (r1.codestudio = diretor.idestudio) diretor
r3 ← r2 ⋈ (r2.id = filme.diretorid) filme
r4 ← r3 ⋈ (r3.codigo = participa.codfilme) participa
r5 ← σ nomeator = 'Al Pacino' (ator)
r6 ← r4 ⋈ (r4.codator = r5.codigo) r5
r7 ← π nomediretor (r6)
```

---
