# Revisão SQL — Dança dos Famosos

## Esquema Relacional (Tabelas)

| Tabela | Colunas |
| :--- | :--- |
| **competidores** | **id_competidor** (PK), nome_competidor, email, data_nascimento, is_celebridade, is_flamengo |
| **estilos** | **id_estilo** (PK), nome_estilo, ritmo |
| **coreografos** | **id_coreografo** (PK), nome_coreografo, nacionalidade, idade |
| **apresentacoes** | **id_apresentacao** (PK), titulo, data_gravacao, nota_media, idioma_musica, id_estilo (FK), id_coreografo (FK) |
| **competidor_apresentacao** | **id_competidor** (PK, FK), **id_apresentacao** (PK, FK), is_principal, pontuacao, tempo_dancado_segundos |
| **avaliadores** | **id_avaliador** (PK), nome_avaliador, profissão, tempo_experiencia |
| **notas** | **id_avaliador** (PK, FK), **id_apresentacao** (PK, FK), nota, comentário |

> Legenda: campos em **negrito** são chaves primárias (PK); campos com `(FK)` são chaves estrangeiras.

---

## Consultas SQL

### 1. Listar o nome do coreógrafo e a quantidade total de segundos dançados pelos competidores que são celebridades (`is_celebridade = TRUE`) em suas apresentações.

```sql
SELECT co.nome_coreografo,
       co.id_coreografo,
       SUM(ca.tempo_dancado_segundos) AS total_segundos
FROM coreografos co
INNER JOIN apresentacoes ap ON ap.id_coreografo = co.id_coreografo
INNER JOIN competidor_apresentacao ca ON ca.id_apresentacao = ap.id_apresentacao
INNER JOIN competidores com ON com.id_competidor = ca.id_competidor AND com.is_celebridade = TRUE
GROUP BY co.id_coreografo, co.nome_coreografo;
```

---

### 2. Retorne os competidores que nunca participaram de nenhuma apresentação.

**Opção 1 (`NOT IN`):**

```sql
SELECT com.id_competidor, com.nome_competidor
FROM competidores com
WHERE com.id_competidor NOT IN (
    SELECT ca.id_competidor
    FROM competidor_apresentacao ca
);
```

**Opção 2 (`LEFT JOIN`):**

```sql
SELECT com.nome_competidor, com.id_competidor
FROM competidores com
LEFT JOIN competidor_apresentacao ca ON ca.id_competidor = com.id_competidor
WHERE ca.id_competidor IS NULL;
```

---

### 3. Retorne os competidores que participaram de todas as apresentações do coreógrafo "Justin Arthur Coelho".

```sql
SELECT com.id_competidor, com.nome_competidor
FROM competidores com
INNER JOIN competidor_apresentacao ca ON ca.id_competidor = com.id_competidor
INNER JOIN apresentacoes ap ON ap.id_apresentacao = ca.id_apresentacao
INNER JOIN coreografos co ON co.id_coreografo = ap.id_coreografo
WHERE co.nome_coreografo = 'Justin Arthur Coelho'
GROUP BY com.id_competidor, com.nome_competidor
HAVING COUNT(DISTINCT ca.id_apresentacao) = (
    SELECT COUNT(*)
    FROM coreografos co1
    INNER JOIN apresentacoes ap1 ON co1.id_coreografo = ap1.id_coreografo
    WHERE co1.nome_coreografo = 'Justin Arthur Coelho'
);
```

---

### 4. Retorne a quantidade de competidores que foram coadjuvantes (`is_principal = FALSE`) em apresentações do estilo "Guizaao Universitário".

**Opção 1 (junção implícita no `WHERE`):**

```sql
SELECT COUNT(DISTINCT ca.id_competidor) AS qtd_competidores
FROM competidor_apresentacao ca, apresentacoes ap, estilos es
WHERE ca.id_apresentacao = ap.id_apresentacao
  AND ap.id_estilo = es.id_estilo
  AND ca.is_principal = FALSE
  AND es.nome_estilo = 'Guizaao Universitário';
```

**Opção 2 (`INNER JOIN`):**

```sql
SELECT COUNT(DISTINCT ca.id_competidor) AS qtd_competidores
FROM competidor_apresentacao ca
INNER JOIN apresentacoes ap ON ap.id_apresentacao = ca.id_apresentacao
INNER JOIN estilos es ON es.id_estilo = ap.id_estilo
WHERE ca.is_principal = FALSE
  AND es.nome_estilo = 'Guizaao Universitário';
```

---

### 5. Encontre os competidores que não participaram de apresentações com música em idioma espanhol.

**Opção 1 (`NOT IN`):**

```sql
SELECT com.id_competidor, com.nome_competidor
FROM competidores com
WHERE com.id_competidor NOT IN (
    SELECT ca.id_competidor
    FROM competidor_apresentacao ca
    INNER JOIN apresentacoes ap ON ap.id_apresentacao = ca.id_apresentacao
    WHERE LOWER(ap.idioma_musica) = 'espanhol'
);
```

**Opção 2 (`EXCEPT`):**

```sql
SELECT id_competidor, nome_competidor
FROM competidores
EXCEPT
SELECT com.id_competidor, com.nome_competidor
FROM competidores com
INNER JOIN competidor_apresentacao ca ON ca.id_competidor = com.id_competidor
INNER JOIN apresentacoes ap ON ap.id_apresentacao = ca.id_apresentacao
WHERE LOWER(ap.idioma_musica) = 'espanhol';
```

**Opção 3 (`LEFT JOIN` + `HAVING`):**

```sql
SELECT com.id_competidor, com.nome_competidor
FROM competidores com
LEFT JOIN competidor_apresentacao ca ON ca.id_competidor = com.id_competidor
LEFT JOIN apresentacoes ap ON ap.id_apresentacao = ca.id_apresentacao
                          AND LOWER(ap.idioma_musica) = 'espanhol'
GROUP BY com.id_competidor, com.nome_competidor
HAVING COUNT(ap.id_apresentacao) = 0;
```

---

### 6. Retorne as apresentações em que pelo menos um competidor é celebridade (`is_celebridade = TRUE`), participou como competidor principal (`is_principal = TRUE`) e dançou pelo menos 60 segundos.

```sql
SELECT DISTINCT ap.id_apresentacao, ap.titulo
FROM apresentacoes ap
INNER JOIN competidor_apresentacao ca ON ca.id_apresentacao = ap.id_apresentacao
INNER JOIN competidores com ON com.id_competidor = ca.id_competidor
WHERE com.is_celebridade = TRUE
  AND ca.is_principal = TRUE
  AND ca.tempo_dancado_segundos >= 60;
```

---

### 7. Para cada apresentação, retorne o título da apresentação e a quantidade de competidores que participaram como competidores principais (`is_principal = TRUE`).

```sql
SELECT
    ap.titulo,
    COUNT(ca.id_competidor) AS qtd_principais
FROM apresentacoes ap
LEFT JOIN competidor_apresentacao ca
    ON ca.id_apresentacao = ap.id_apresentacao
    AND ca.is_principal = TRUE
GROUP BY ap.id_apresentacao, ap.titulo;
```

---

### 8. Retorne os competidores que participaram em pelo menos três apresentações avaliadas pelo avaliador "Raoni Gaudêncio Malheiros".

```sql
SELECT com.id_competidor, com.nome_competidor
FROM competidores com
INNER JOIN competidor_apresentacao ca ON ca.id_competidor = com.id_competidor
INNER JOIN notas n ON n.id_apresentacao = ca.id_apresentacao
INNER JOIN avaliadores av ON av.id_avaliador = n.id_avaliador
WHERE av.nome_avaliador = 'Raoni Gaudêncio Malheiros'
GROUP BY com.id_competidor, com.nome_competidor
HAVING COUNT(DISTINCT ca.id_apresentacao) >= 3;
```

---

### 9. Para cada coreógrafo, retorne a quantidade de apresentações por idioma da música.

```sql
SELECT co.id_coreografo,
       co.nome_coreografo,
       ap.idioma_musica,
       COUNT(DISTINCT ap.id_apresentacao)
FROM coreografos co
LEFT JOIN apresentacoes ap ON co.id_coreografo = ap.id_coreografo
GROUP BY co.nome_coreografo, co.id_coreografo, ap.idioma_musica;
```

---

### 10. Retorne o título e a data de gravação de todas as apresentações cujo título contenha a palavra "Vasco Vice" em qualquer parte da string (maiúsculas/minúsculas devem ser ignoradas).

```sql
SELECT ap.titulo, ap.data_gravacao
FROM apresentacoes ap
WHERE LOWER(ap.titulo) LIKE '%vasco vice%';
```

---

### 11. Liste o título, a nota média da apresentação e a data de gravação de todas as apresentações, ordenando o resultado da apresentação com a nota mais alta para a nota mais baixa. Se duas apresentações tiverem a mesma nota média, a mais recente deve aparecer primeiro.

*Observação: utilize a média das notas da tabela `notas` para calcular a nota média da apresentação.*

```sql
SELECT ap.titulo,
       AVG(n.nota) AS media_notas,
       ap.data_gravacao
FROM apresentacoes ap
LEFT JOIN notas n ON n.id_apresentacao = ap.id_apresentacao
GROUP BY ap.id_apresentacao, ap.titulo, ap.data_gravacao
ORDER BY media_notas DESC, ap.data_gravacao DESC;
```

---

### 12. Retorne o título, a data de gravação e a média das notas de todas as apresentações que possuem uma média das notas maior que a média das notas de qualquer apresentação do estilo 'Piseiro Gótico'.

```sql
SELECT ap.titulo,
       ap.data_gravacao,
       AVG(n.nota) AS media_notas
FROM apresentacoes ap
INNER JOIN notas n ON n.id_apresentacao = ap.id_apresentacao
GROUP BY ap.id_apresentacao, ap.titulo, ap.data_gravacao
HAVING AVG(n.nota) > ALL (
    SELECT AVG(n1.nota)
    FROM notas n1
    INNER JOIN apresentacoes ap1 ON n1.id_apresentacao = ap1.id_apresentacao
    INNER JOIN estilos es ON es.id_estilo = ap1.id_estilo
    WHERE es.nome_estilo = 'Piseiro Gótico'
    GROUP BY ap1.id_apresentacao
);
```

---

### 13. Para cada apresentação, retorne o título da apresentação e a quantidade de avaliadores que deram nota superior a 9.0.

```sql
SELECT
    ap.titulo,
    COUNT(n.id_avaliador) AS qntd
FROM apresentacoes ap
LEFT JOIN notas n
    ON n.id_apresentacao = ap.id_apresentacao
    AND n.nota > 9.0
GROUP BY ap.id_apresentacao, ap.titulo;
```

---

### 14. Encontre os avaliadores que avaliaram todas as apresentações do coreógrafo "Deborah Colker".

```sql
SELECT av.id_avaliador, av.nome_avaliador
FROM avaliadores av
INNER JOIN notas n ON n.id_avaliador = av.id_avaliador
INNER JOIN apresentacoes ap ON ap.id_apresentacao = n.id_apresentacao
INNER JOIN coreografos co ON co.id_coreografo = ap.id_coreografo
WHERE co.nome_coreografo = 'Deborah Colker'
GROUP BY av.id_avaliador, av.nome_avaliador
HAVING COUNT(DISTINCT n.id_apresentacao) = (
    SELECT COUNT(ap1.id_apresentacao)
    FROM apresentacoes ap1
    INNER JOIN coreografos co1 ON co1.id_coreografo = ap1.id_coreografo
    WHERE co1.nome_coreografo = 'Deborah Colker'
);
```

---

### 15. Retorne o nome do competidor e a média das notas que ele recebeu em todas as apresentações que participou como competidor principal.

```sql
SELECT com.nome_competidor,
       com.id_competidor,
       AVG(n.nota) AS media_notas
FROM competidores com
INNER JOIN competidor_apresentacao ca
    ON com.id_competidor = ca.id_competidor
    AND ca.is_principal = TRUE
INNER JOIN notas n ON ca.id_apresentacao = n.id_apresentacao
GROUP BY com.id_competidor, com.nome_competidor;
```