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

## Questão 2 — Evento, Cliente, Local e Reserva

### Esquema Relacional (Tabelas)

| Tabela | Colunas |
| :--- | :--- |
| **evento** | **cod_evento** (PK), nome, data, horario, valor, cod_local (FK), cod_cliente (FK) |
| **cliente** | **cod_cliente** (PK), nome, telefone, rua, bairro, numero, complemento, cep |
| **local** | **cod_local** (PK), nome_local, descricao |
| **reserva** | **cod_reserva** (PK), data, horario, cod_local (FK), cod_cliente (FK) |

> Legenda: campos em **negrito** são chaves primárias (PK); campos com `(FK)` são chaves estrangeiras.

---

### Consultas em Álgebra Relacional

#### a) Recupere o nome e o telefone dos clientes que moram no bairro Valentina.

```text
r1 ← σ bairro = 'Valentina' (cliente)
r2 ← π nome, telefone (r1)
```

---

#### b) Recupere o local e valor dos eventos "5o Encontro do TAIL".

```text
r1 ← σ nome = '5o Encontro do TAIL' (evento)
r2 ← r1 ⋈ (r1.cod_local = local.cod_local) local
r3 ← π nome_local, valor (r2)
```

---

#### c) Recupere os eventos organizados pelo cliente Barba.

```text
r1 ← σ nome = 'Barba' (cliente)
r2 ← r1 ⋈ (r1.cod_cliente = evento.cod_cliente) evento
r3 ← π evento.cod_evento, evento.nome, evento.data, evento.horario, evento.valor, evento.cod_local, evento.cod_cliente (r2)
```

---

#### d) Recupere a descrição, o horário e o valor de todos os eventos agendados para o dia 28/07.

```text
r1 ← σ data = '28/07' (evento)
r2 ← r1 ⋈ (r1.cod_local = local.cod_local) local
r3 ← π local.descricao, r1.horario, r1.valor (r2)
```

---

#### e) Recupere os dados de todos os locais que não possuem reserva.

```text
r1 ← π cod_local (local)
r2 ← π cod_local (reserva)
r3 ← r1 - r2
r4 ← r3 ⋈ (r3.cod_local = local.cod_local) local
r5 ← π local.cod_local, local.nome_local, local.descricao (r4)
```

---

#### f) Recupere o nome do cliente que realizou o evento de código C234.

```text
r1 ← σ cod_evento = 'C234' (evento)
r2 ← π cod_cliente (r1)
r3 ← r2 ⋈ (r2.cod_cliente = cliente.cod_cliente) cliente
r4 ← π nome (r3)
```

---

#### g) Recupere os nomes dos clientes que realizaram ou agendaram eventos com um valor maior do que R$ 4.000,00 no Salão de Festas Principal1.

```text
r1 ← σ valor > 4000 (evento)
r2 ← σ nome_local = 'Salão de Festas Principal1' (local)
r3 ← r1 ⋈ (r1.cod_local = r2.cod_local) r2
r4 ← π cod_cliente (r3)
r5 ← cliente ⋈ (cliente.cod_cliente = r4.cod_cliente) r4
r6 ← π nome (r5)
```

---

#### h) Recupere o nome e o telefone dos clientes que têm reservas para o dia 10/05 para o Salão Primavera2.

```text
r1 ← σ data = '10/05' (reserva)
r2 ← σ nome_local = 'Salão Primavera2' (local)
r3 ← r2 ⋈ (r2.cod_local = r1.cod_local) r1
r4 ← cliente ⋈ (cliente.cod_cliente = r3.cod_cliente) r3
r5 ← π nome, telefone (r4)
```

---

#### i) Liste os locais para os quais existe ou uma reserva ou um evento agendado para o dia 12/06.

```text
r1 ← σ data = '12/06' (evento)
r2 ← π cod_local (r1)
r3 ← σ data = '12/06' (reserva)
r4 ← π cod_local (r3)
r5 ← r2 ∪ r4
r6 ← r5 ⋈ (r5.cod_local = local.cod_local) local
r7 ← π local.cod_local, local.nome_local, local.descricao (r6)
```

---

#### j) Recupere os nomes de todos os clientes e os códigos dos eventos que eles já promoveram, caso eles tenham promovido algum evento.

```text
r1 ← ρ nome_evento ← nome (evento)
r2 ← cliente ⟕ (cliente.cod_cliente = r1.cod_cliente) r1
r3 ← π nome, cod_evento (r2)
```