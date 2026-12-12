# Documentação do código de banco de dados – FUT SCOREMATCH

Este documento explica **só as partes do sistema que falam com o banco**: a conexão, os scripts SQL, a estrutura do banco e cada consulta. A interface (`app.py`) não é explicada aqui. Basta saber que ela nunca escreve SQL: ela só chama as funções de `database.py`.

```
app.py  ──chama──▶  database.py  ──usa──▶  conexao.py  ──driver──▶  MySQL
(telas)             (todo o SQL)           (abre conexões,
                                            roda scripts .sql)
```

---

## Sumário

1. [Conexão com o MySQL – `conexao.py`](#1-conexão-com-o-mysql--conexaopy)
2. [Execução das consultas – `database.py`](#2-execução-das-consultas--databasepy)
3. [Estrutura do banco – `sql/01_criar_banco.sql`](#3-estrutura-do-banco--sql01_criar_bancosql)
4. [Consultas do time (T1–T3)](#4-consultas-do-time-t1t3)
5. [Consultas dos jogadores (J1–J7)](#5-consultas-dos-jogadores-j1j7)
6. [Consultas das Weekend Leagues (S1–S4)](#6-consultas-das-weekend-leagues-s1s4)
7. [Consultas das partidas (P1–P7)](#7-consultas-das-partidas-p1p7)
8. [Relatórios (R1–R13)](#8-relatórios-r1r13)
9. [Como os erros do banco chegam ao usuário](#9-como-os-erros-do-banco-chegam-ao-usuário)
10. [Mapa: onde cada consulta aparece no sistema](#10-mapa-onde-cada-consulta-aparece-no-sistema)

---

## 1. Conexão com o MySQL – `conexao.py`

Esse arquivo tem uma única responsabilidade: **abrir conexões e executar os scripts `.sql`**. Ele não contém nenhuma consulta do sistema.

### 1.1 Onde ficam os dados de acesso

| Item | O que faz |
|---|---|
| `pasta_base()` | Devolve a pasta do programa. Rodando como `.py`, é a pasta do arquivo; rodando como `.exe` (PyInstaller, `sys.frozen`), é a pasta do executável. Assim o `config.ini` e a pasta `sql/` são encontrados nos dois casos. |
| `CAMINHO_CONFIG`, `PASTA_SQL` | Caminhos do `config.ini` e da pasta `sql/`, montados a partir de `pasta_base()`. |
| `carregar_config()` | Lê a seção `[mysql]` do `config.ini` com o `configparser` e devolve um dicionário: `host`, `port`, `user`, `password`, `database`. Se o arquivo ou a seção não existirem, levanta `ErroConexao` com uma mensagem explicando o que fazer. |

**Por que um arquivo de configuração?** A senha não fica no código e o professor pode usar o MySQL dele só editando o `config.ini`, sem mexer no programa. O `config.ini` está no `.gitignore`; o que vai para o GitHub é o `config.exemplo.ini`.

### 1.2 `conectar(usar_banco=True)`

Abre e devolve uma conexão com `mysql.connector.connect(use_pure=True, **config)`.

- **`usar_banco=False`** remove o nome do banco da configuração e conecta **só ao servidor**. Isso é necessário para verificar se o banco existe e para criá-lo, já que não dá para conectar a um banco que ainda não existe.
- **`use_pure=True`** usa a versão do conector escrita em Python puro. A versão compilada em C fechava o programa no Python 3.14 ao abrir a conexão.
- Os erros do driver são **traduzidos** para `ErroConexao`, com mensagem em português:

| Erro do MySQL | Mensagem mostrada |
|---|---|
| `ER_ACCESS_DENIED_ERROR` (1045) | Usuário ou senha incorretos |
| `ER_BAD_DB_ERROR` (1049) | O banco não existe no servidor |
| qualquer outro | Não foi possível conectar; verifique se o MySQL está rodando |

> O driver `mysql-connector-python` só **transporta** o SQL até o servidor. Ele não gera consulta nenhuma, como o enunciado exige.

### 1.3 `banco_existe()`

Conecta só ao servidor e executa:

```sql
SHOW DATABASES LIKE %s
```

passando o nome do banco do `config.ini`. Se voltar uma linha, o banco existe.

### 1.4 `dividir_script(texto)`: separar um arquivo `.sql` em comandos

O driver executa **um comando por vez**, então o script precisa ser quebrado em comandos antes. A função percorre o arquivo linha a linha:

1. Ignora linhas vazias e linhas de comentário (`--`).
2. Junta as linhas até encontrar uma que termine com o **delimitador atual** (normalmente `;`). Aí fecha um comando.
3. Trata a palavra **`DELIMITER`**. O trigger tem vários `;` dentro do `BEGIN ... END`, então o script troca o delimitador para `$$` antes dele e volta para `;` depois. O `DELIMITER` **não é um comando SQL**: ele existe só no Workbench e no cliente de linha de comando. Por isso o programa interpreta essa palavra sozinho e não a envia ao servidor.

### 1.5 `executar_script(nome_arquivo)`

Lê `sql/<nome_arquivo>`, divide em comandos e executa todos numa conexão ao servidor:

```python
for comando in comandos:
    cursor.execute(comando)
    if cursor.with_rows:
        cursor.fetchall()
conn.commit()
```

- `fetchall()` descarta resultados de comandos que devolvem linhas. Sem isso, o driver recusaria o próximo `execute`.
- Em caso de erro, faz `rollback()` e repassa o erro. A conexão é sempre fechada no `finally`.

> **Observação:** comandos DDL (`CREATE TABLE`, `CREATE VIEW`...) fazem *commit* implícito no MySQL. O rollback só desfaz os comandos DML do script.

---

## 2. Execução das consultas – `database.py`

Aqui está **todo o SQL do sistema**. Cada consulta fica numa constante com um código (`SQL_T1`, `SQL_J2`, `SQL_R8`...) e é usada por uma função com nome em português (`cadastrar_time`, `listar_jogadores`, `melhor_semana`...).

### 2.1 Aliases de erro

```python
ErroBanco       = mysql.connector.Error
ErroIntegridade = mysql.connector.IntegrityError
ErroConexao     = conexao.ErroConexao
```

Assim a interface trata os erros do banco sem precisar importar o driver.

### 2.2 Funções auxiliares (o "motor" das consultas)

| Função | Uso | Como funciona |
|---|---|---|
| `_executar(codigo, sql, params)` | `INSERT`, `UPDATE`, `DELETE` | Abre a conexão, `cursor.execute(sql, params)`, **`commit()`**, devolve `rowcount`. Em erro: **`rollback()`** e repassa o erro. Sempre fecha a conexão. |
| `_consultar(codigo, sql, params)` | `SELECT` com várias linhas | `execute` + `fetchall()`. Devolve uma lista de tuplas. |
| `_consultar_um(codigo, sql, params)` | `SELECT` de uma linha só | Usa `_consultar` e devolve a primeira linha, ou `None`. |
| `_verificar(codigo, sql)` | Segurança | Impede executar uma constante SQL vazia e avisa qual código está faltando. |

### 2.3 Parâmetros `%s`: os valores nunca entram no texto do SQL

Todas as consultas recebem os valores digitados pelo usuário através de **marcadores `%s`**, e os valores vão separados numa tupla:

```python
_executar("J4", SQL_J4, (overall, posicao, id_jogador))
```

O driver envia o comando e os valores **separadamente** e faz o *escape* de cada valor. Isso:

- **impede SQL Injection**: um nome como `'; DROP TABLE jogos; --` é gravado como texto comum;
- dispensa tratar aspas e acentos manualmente.

> O `%s` é só o **marcador** do driver, não formatação de string do Python. Os números também usam `%s`.

### 2.4 Transações

Cada função de `_executar` é uma transação de **um comando**. Duas operações precisam de **vários comandos que dão certo ou falham juntos**, e por isso controlam a transação manualmente na mesma conexão:

| Função | Comandos na mesma transação | Por quê |
|---|---|---|
| `excluir_jogador` | J6 e depois J7 | Apaga as participações "não jogou" e depois o jogador. Se ele tiver partidas jogadas, o J7 falha pela chave estrangeira e o **rollback desfaz também o J6**, e nada é apagado. |
| `registrar_partida_completa` | P1 e depois um P2 para cada jogador que jogou | A partida e as estatísticas entram juntas. Se uma nota estiver inválida, por exemplo, **nada** fica salvo e não sobra uma partida sem estatísticas. |

O padrão nas duas é:

```python
conn = conexao.conectar()
try:
    cursor = conn.cursor()
    cursor.execute(...)      # 1º comando
    cursor.execute(...)      # 2º comando ...
    conn.commit()            # confirma tudo
except mysql.connector.Error:
    conn.rollback()          # desfaz tudo
    raise
finally:
    conn.close()
```

### 2.5 `iniciar_banco()`

Chamada quando o programa abre:

1. Se `banco_existe()` for falso, executa `sql/01_criar_banco.sql`. **No computador do professor, o banco é criado pelo próprio app**, sem Workbench.
2. Abre e fecha uma conexão com o banco, para confirmar que está tudo acessível. Qualquer problema vira `ErroConexao` e é mostrado na tela.

---

## 3. Estrutura do banco – `sql/01_criar_banco.sql`

O script cria o banco (`CREATE DATABASE IF NOT EXISTS futscoreboarder_academico`, com `utf8mb4` para aceitar acentos), seleciona com `USE` e cria, nesta ordem: **tabelas → trigger → views**. A ordem das tabelas respeita as chaves estrangeiras: uma tabela só é criada depois das tabelas que ela referencia.

### 3.1 Tabelas

#### `time`
| Coluna | Tipo | Regra |
|---|---|---|
| `nome` | `VARCHAR(50)` | **PK** |
| `formacao` | `VARCHAR(15)` | obrigatória |

Guarda só o time do usuário. O nome é a chave, por isso não pode ser alterado depois do cadastro.

#### `jogadores`
| Coluna | Tipo | Regra |
|---|---|---|
| `id` | `CHAR(8)` | **PK**, gerado pelo app (8 caracteres hexadecimais aleatórios) |
| `nome` | `VARCHAR(60)` | **UNIQUE** (`uq_nome_jogador`) |
| `overall` | `TINYINT UNSIGNED` | `CHECK (overall BETWEEN 1 AND 99)` |
| `posicao` | `ENUM('GOL','LD','ZAG','LE','VOL','MC','MEI','MD','ME','PD','PE','ATA')` | só valores da lista |
| `ativo` | `BOOLEAN` | padrão `TRUE` |
| `Tnome` | `VARCHAR(50)` | **FK → `time(nome)`** (`fk_possui`) |

> O `ENUM` tem uma vantagem usada nas consultas: o `ORDER BY posicao` segue a **ordem da lista** (goleiro, defesa, meio, ataque), não a ordem alfabética.

#### `weekend_league`
| Coluna | Tipo | Regra |
|---|---|---|
| `num_semana` | `INT` | **PK**, `CHECK (num_semana >= 1)` |
| `Tnome` | `VARCHAR(50)` | **FK → `time(nome)`** (`fk_joga_a`) |

#### `jogos` (entidade fraca de `weekend_league`)
| Coluna | Tipo | Regra |
|---|---|---|
| `num_semana` | `INT` | **PK** (parte 1), **FK → `weekend_league`** `ON DELETE CASCADE` |
| `numero_jogo` | `TINYINT UNSIGNED` | **PK** (parte 2), `CHECK (numero_jogo BETWEEN 1 AND 15)` |
| `adversario` | `VARCHAR(50)` | opcional |
| `gols_feitos`, `gols_sofridos` | `TINYINT UNSIGNED` | obrigatórios |
| `posse` | `TINYINT UNSIGNED` | `CHECK (posse <= 100)` |
| `finalizacoes`, `finalizacoes_no_alvo` | `TINYINT UNSIGNED` | `CHECK (finalizacoes_no_alvo <= finalizacoes)` |
| `resultado` | `ENUM('vitoria','derrota')` | ver `ck_resultado` |

O **`ck_resultado`** garante que o resultado combina com o placar:

```sql
CHECK (gols_feitos = gols_sofridos
       OR (gols_feitos > gols_sofridos) = (resultado = 'vitoria'))
```

- Placar empatado: aceita vitória ou derrota (decidida na prorrogação ou nos pênaltis).
- Placar diferente: "fez mais gols" precisa ter o mesmo valor lógico que "resultado é vitória". Um 3 x 1 marcado como derrota é recusado pelo banco.

`TINYINT UNSIGNED` (0 a 255) já impede valores negativos.

#### `estat_jogadores` (relacionamento N:M entre jogadores e jogos)
| Coluna | Tipo | Regra |
|---|---|---|
| `Jid` | `CHAR(8)` | **PK**, **FK → `jogadores(id)`** (sem cascata) |
| `num_semana`, `numero_jogo` | | **PK**, **FK composta → `jogos`** `ON DELETE CASCADE` |
| `gols`, `assistencias` | `TINYINT UNSIGNED` | podem ser `NULL` |
| `nota` | `DECIMAL(3,1)` | `CHECK (nota BETWEEN 0 AND 10)` |

O **`ck_jogou`** define o que significa "jogou" e "não jogou":

```sql
CHECK ((nota IS NULL) = (gols IS NULL)
   AND (nota IS NULL) = (assistencias IS NULL))
```

Ou os três valores estão preenchidos (jogou), ou os três são `NULL` (não jogou). Não existe linha "meio preenchida".

**Escolha das ações das chaves estrangeiras:**

| FK | Ação | Efeito |
|---|---|---|
| `jogos → weekend_league` | `ON DELETE CASCADE` | Excluir uma WL apaga os jogos dela... |
| `estat_jogadores → jogos` | `ON DELETE CASCADE` | ...e as estatísticas desses jogos |
| `estat_jogadores → jogadores` | padrão (`NO ACTION`) | **Impede excluir um jogador que tem histórico** (erro 1451) |
| `jogadores → time`, `weekend_league → time` | padrão | Impede apagar o time que tem dados |

### 3.2 Trigger `trg_preencher_participacoes`

```sql
CREATE TRIGGER trg_preencher_participacoes
AFTER INSERT ON jogos
FOR EACH ROW
BEGIN
    INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo)
    SELECT id, NEW.num_semana, NEW.numero_jogo
    FROM jogadores
    WHERE ativo = TRUE;
END
```

Toda vez que um jogo é inserido, o banco cria **uma linha em `estat_jogadores` para cada jogador ativo**, com gols, assistências e nota `NULL` ("não jogou"). `NEW` representa a linha que acabou de entrar em `jogos`.

Consequências:

- Cada partida já nasce com o elenco completo daquele momento. Depois a aplicação só **atualiza** a linha de quem jogou (consulta P2).
- A tela da partida (P6) mostra todo o elenco, inclusive quem não jogou.
- Como `COUNT(nota)` e `AVG(nota)` **ignoram `NULL`**, as linhas "não jogou" não estragam a contagem de partidas nem as médias.

### 3.3 Views (estatísticas calculadas)

As estatísticas **não são gravadas**: são calculadas na hora a partir de `jogos` e `estat_jogadores`. Assim é impossível ficarem desatualizadas depois de uma edição ou exclusão.

#### `estat_time`: estatísticas do time em todas as WLs
```sql
SELECT t.nome,
       ROUND(100 * SUM(g.resultado = 'vitoria') / NULLIF(COUNT(g.numero_jogo), 0), 1) AS porcent_vitorias,
       ROUND(AVG(g.posse), 1)          AS media_posse,
       ROUND(AVG(g.gols_feitos), 2)    AS media_feitos,
       ROUND(AVG(g.gols_sofridos), 2)  AS media_sofridos,
       ROUND(100 * SUM(g.finalizacoes_no_alvo) / NULLIF(SUM(g.finalizacoes), 0), 1) AS precisao_finali,
       COALESCE(SUM(g.gols_sofridos), 0) AS total_sofridos,
       COALESCE(SUM(g.gols_feitos), 0)   AS total_feitos,
       COUNT(g.numero_jogo)              AS jogos,
       COALESCE(SUM(g.resultado = 'vitoria'), 0) AS vitorias,
       COALESCE(SUM(g.resultado = 'derrota'), 0) AS derrotas
FROM time t
LEFT JOIN weekend_league w ON w.Tnome = t.nome
LEFT JOIN jogos g ON g.num_semana = w.num_semana
GROUP BY t.nome;
```
Técnicas usadas:
- **`SUM(condição)`**: no MySQL, uma comparação vale 1 (verdadeiro) ou 0 (falso). Somar `resultado = 'vitoria'` **conta as vitórias** sem precisar de `CASE`.
- **`NULLIF(x, 0)`**: evita divisão por zero. Se não há jogos, o divisor vira `NULL` e o resultado também, em vez de dar erro.
- **`LEFT JOIN`**: o time aparece mesmo sem nenhuma WL ou jogo. `COALESCE(..., 0)` troca os `NULL` por zero nos totais.
- **Precisão de finalização** = finalizações no alvo ÷ finalizações × 100.

#### `estat_time_semana`: as mesmas colunas por WL
Mesmo cálculo, direto em `jogos`, com `GROUP BY num_semana`. Só aparecem as WLs que já têm pelo menos um jogo.

#### `estat_jogadores_total`: totais de cada jogador
```sql
SELECT j.id AS Jid, j.nome, j.posicao, j.ativo,
       COUNT(e.nota) AS partidas_jogadas,
       COALESCE(SUM(e.gols), 0) AS gols,
       COALESCE(SUM(e.assistencias), 0) AS assistencias,
       ROUND(AVG(e.nota), 2) AS nota_media
FROM jogadores j
LEFT JOIN estat_jogadores e ON e.Jid = j.id
GROUP BY j.id, j.nome, j.posicao, j.ativo;
```
- **`COUNT(e.nota)`** conta só as linhas com nota, ou seja, **só as partidas em que ele jogou**. Um `COUNT(*)` contaria também as linhas "não jogou" criadas pelo trigger.
- **`LEFT JOIN`**: jogadores sem nenhuma partida aparecem com 0 jogos.

#### `estat_jogadores_semana`: totais de cada jogador por WL
Igual à anterior, com `JOIN` (não `LEFT JOIN`) e `GROUP BY` incluindo `e.num_semana`. Gera uma linha por jogador por WL.

---

## 4. Consultas do time (T1–T3)

| Código | Função | SQL | Explicação |
|---|---|---|---|
| **T1** | `cadastrar_time(nome, formacao)` | `INSERT INTO time (nome, formacao) VALUES (%s, %s)` | Cria o time. Se já existir um time com o mesmo nome, a PK gera o erro 1062. |
| **T2** | `buscar_time()` | `SELECT nome, formacao FROM time LIMIT 1` | Devolve o time do usuário, ou `None` se ainda não foi cadastrado. `LIMIT 1` porque o sistema trabalha com um único time. |
| **T3** | `atualizar_formacao(nome, formacao)` | `UPDATE time SET formacao = %s WHERE nome = %s` | Troca a formação. O nome não muda, porque é a chave. |

---

## 5. Consultas dos jogadores (J1–J7)

| Código | Função | SQL / explicação |
|---|---|---|
| **J1** | `cadastrar_jogador(id, nome, overall, posicao, nome_time)` | `INSERT INTO jogadores (id, nome, overall, posicao, Tnome) VALUES (%s, %s, %s, %s, %s)`. O `id` vem do app (`uuid4().hex[:8]`), e `ativo` fica com o padrão `TRUE`. Nome repetido gera o erro 1062 por causa do `UNIQUE`. Overall fora de 1–99 é barrado pelo `CHECK`. |
| **J2** | `listar_jogadores()` | `SELECT id, nome, overall, posicao, ativo FROM jogadores ORDER BY ativo DESC, posicao, overall DESC, nome`. Elenco completo: ativos primeiro, depois por posição (na ordem do `ENUM`), overall decrescente e nome. |
| **J3** | `listar_jogadores_ativos()` | `SELECT id, nome, overall, posicao FROM jogadores WHERE ativo = TRUE ORDER BY posicao, overall DESC, nome`. Lista do "quem jogou" ao registrar uma partida. |
| **J4** | `atualizar_jogador(id, overall, posicao)` | `UPDATE jogadores SET overall = %s, posicao = %s WHERE id = %s` |
| **J5** | `definir_ativo(id, ativo)` | `UPDATE jogadores SET ativo = %s WHERE id = %s`. Desativar tira o jogador das próximas partidas, porque o trigger só pega ativos, mas mantém o histórico. |
| **J6** | (dentro de `excluir_jogador`) | `DELETE FROM estat_jogadores WHERE Jid = %s AND nota IS NULL`. Apaga só as linhas "não jogou". |
| **J7** | (dentro de `excluir_jogador`) | `DELETE FROM jogadores WHERE id = %s` |

**Exclusão de jogador (J6 + J7 na mesma transação).** Mesmo um jogador que nunca jogou tem linhas em `estat_jogadores`, criadas pelo trigger com valores `NULL`. Essas linhas bloqueariam o `DELETE` pela FK. Por isso:

1. **J6** apaga as linhas `NULL` dele.
2. **J7** apaga o jogador.
   - **Nunca jogou:** não sobra nenhuma linha que o referencie, então a exclusão funciona.
   - **Já jogou:** sobram linhas com nota, a FK bloqueia (erro **1451**) e o **rollback** devolve também as linhas apagadas no J6. O app então oferece **desativar** o jogador (J5).

---

## 6. Consultas das Weekend Leagues (S1–S4)

| Código | Função | SQL | Explicação |
|---|---|---|---|
| **S1** | `cadastrar_semana(num, nome_time)` | `INSERT INTO weekend_league (num_semana, Tnome) VALUES (%s, %s)` | O app sugere o próximo número (maior + 1). WL repetida gera o erro 1062. |
| **S2** | `listar_semanas()` | `SELECT num_semana FROM weekend_league ORDER BY num_semana` | A função devolve uma lista simples de números (`[1, 2, 3]`). |
| **S3** | `excluir_semana(num)` | `DELETE FROM weekend_league WHERE num_semana = %s` | As **cascatas** apagam os jogos da WL e, a partir deles, as estatísticas. |
| **S4** | `proximo_numero_jogo(num)` | `SELECT COALESCE(MAX(numero_jogo), 0) + 1 FROM jogos WHERE num_semana = %s` | Número do próximo jogo da WL. Sem jogos, `MAX` dá `NULL`, o `COALESCE` troca por 0 e o resultado é 1. Se der 16, o app bloqueia novos registros; o `CHECK` 1–15 também bloquearia. |

---

## 7. Consultas das partidas (P1–P7)

### P1: registrar a partida
```sql
INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
```
Ao executar, o **trigger** cria as linhas "não jogou" de todo o elenco ativo. Os `CHECK` da tabela validam a posse, as finalizações, o número do jogo e a coerência do resultado.

### P2: lançar ou corrigir a estatística de um jogador (*upsert*)
```sql
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota)
VALUES (%s, %s, %s, %s, %s, %s) AS novo
ON DUPLICATE KEY UPDATE
    gols = novo.gols,
    assistencias = novo.assistencias,
    nota = novo.nota
```
- Se a linha **ainda não existe**, faz um `INSERT` normal.
- Se **já existe** (o caso comum, porque o trigger já criou a linha `NULL`), a PK duplicada aciona o **`ON DUPLICATE KEY UPDATE`**, que atualiza os valores.
- `AS novo` dá um nome à linha que se tentou inserir, para usar `novo.gols` etc. Essa sintaxe existe a partir do **MySQL 8.0.19** e substitui a função `VALUES()`, que está obsoleta.

Usada em dois lugares: dentro de `registrar_partida_completa`, uma vez por jogador que jogou, e em `lancar_estatistica`, ao corrigir um jogador já registrado.

**`registrar_partida_completa`** = P1 + um P2 para cada jogador que jogou, **numa transação só**. Se qualquer comando falhar, nada fica salvo.

### P3: partidas de uma WL
```sql
SELECT numero_jogo, adversario, gols_feitos, gols_sofridos, posse,
       finalizacoes, finalizacoes_no_alvo, resultado
FROM jogos
WHERE num_semana = %s
ORDER BY numero_jogo
```

### P4: editar uma partida
```sql
UPDATE jogos
SET adversario = %s, gols_feitos = %s, gols_sofridos = %s, posse = %s,
    finalizacoes = %s, finalizacoes_no_alvo = %s, resultado = %s
WHERE num_semana = %s AND numero_jogo = %s
```
A partida é localizada pela **chave composta** (`num_semana`, `numero_jogo`). Os `CHECK` também valem no `UPDATE`.

### P5: excluir uma partida
```sql
DELETE FROM jogos WHERE num_semana = %s AND numero_jogo = %s
```
As estatísticas dos jogadores nessa partida saem pela **cascata**.

### P6: jogadores de uma partida
```sql
SELECT e.Jid, j.nome, j.posicao, e.gols, e.assistencias, e.nota
FROM estat_jogadores e
JOIN jogadores j ON j.id = e.Jid
WHERE e.num_semana = %s AND e.numero_jogo = %s
ORDER BY e.nota IS NULL, j.posicao, j.nome
```
- O `JOIN` traz o nome e a posição de cada `Jid`.
- **`ORDER BY e.nota IS NULL`**: a expressão vale 0 para quem jogou e 1 para quem não jogou. Quem jogou aparece primeiro, e dentro de cada grupo a ordem é por posição e nome.

### P7: marcar que o jogador não jogou
```sql
UPDATE estat_jogadores
SET gols = NULL, assistencias = NULL, nota = NULL
WHERE Jid = %s AND num_semana = %s AND numero_jogo = %s
```
Os três campos viram `NULL` **juntos**, como exige o `ck_jogou`. A linha não é apagada, para manter o elenco completo da partida.

---

## 8. Relatórios (R1–R13)

### R1, R2, R3: resumos do time (usam as views)

| Código | Função | Fonte | Filtro |
|---|---|---|---|
| **R1** | `resumo_semana(num)` | `estat_time_semana` | `WHERE num_semana = %s` |
| **R2** | `resumo_todas_semanas()` | `estat_time_semana` | todas, `ORDER BY num_semana` |
| **R3** | `resumo_geral()` | `estat_time` | `LIMIT 1` (time único) |

As três devolvem as mesmas colunas: % de vitórias, posse média, médias de gols feitos e sofridos, precisão de finalização, totais de gols, jogos, vitórias e derrotas. A única diferença é que R3 começa pelo **nome do time** e R1/R2 pelo **número da semana**. Toda a lógica de cálculo está nas views (seção 3.3), então as consultas ficam simples.

### R4, R5, R6: rankings gerais (usam `estat_jogadores_total`)

```sql
-- R4: artilheiros
SELECT nome, posicao, partidas_jogadas, gols, assistencias, nota_media
FROM estat_jogadores_total
WHERE partidas_jogadas > 0
ORDER BY gols DESC, assistencias DESC, nota_media DESC, nome
```
- **R5** (assistências): igual, com `ORDER BY assistencias DESC, gols DESC, ...`.
- **R6** (nota média): `WHERE partidas_jogadas >= %s` (mínimo de jogos definido pelo usuário) e `ORDER BY nota_media DESC, partidas_jogadas DESC, nome`.
- `WHERE partidas_jogadas > 0` tira do ranking quem nunca jogou.
- Os **critérios de desempate** ficam no próprio `ORDER BY` (gols, depois assistências, depois nota, depois nome).

### R7: ranking de uma WL (usa `estat_jogadores_semana`)
```sql
SELECT nome, posicao, partidas_jogadas, gols, assistencias, nota_media
FROM estat_jogadores_semana
WHERE num_semana = %s AND partidas_jogadas > 0
ORDER BY nota_media DESC, gols DESC, nome
```
Destaques da semana, ordenados pela nota média.

### R8 e R9: melhor e pior WL (subconsulta com comparação de linha)
```sql
-- R8: melhor WL
SELECT num_semana, jogos, vitorias, derrotas, porcent_vitorias
FROM estat_time_semana
WHERE (vitorias, porcent_vitorias) = (
    SELECT vitorias, porcent_vitorias
    FROM estat_time_semana
    ORDER BY vitorias DESC, porcent_vitorias DESC
    LIMIT 1)
ORDER BY num_semana
```
- **Critério:** mais vitórias, como no ranking da própria WL; se empatar, o maior aproveitamento.
- A **subconsulta** encontra o par (vitórias, %) da melhor semana.
- A **comparação de linha** `(a, b) = (subconsulta)` compara as duas colunas ao mesmo tempo.
- **Por que não só `ORDER BY ... LIMIT 1`?** Porque assim **todas as semanas empatadas** com a melhor aparecem, e não uma escolhida ao acaso.
- **R9** (pior WL) é idêntica, com `ORDER BY vitorias ASC, porcent_vitorias ASC` na subconsulta.

### R10: desempenho por posição (agregação com `LEFT JOIN`)
```sql
SELECT j.posicao,
       COUNT(DISTINCT j.id) AS jogadores,
       COUNT(e.nota) AS partidas,
       COALESCE(SUM(e.gols), 0) AS gols,
       COALESCE(SUM(e.assistencias), 0) AS assistencias,
       ROUND(AVG(e.nota), 2) AS nota_media
FROM jogadores j
LEFT JOIN estat_jogadores e ON e.Jid = j.id
GROUP BY j.posicao
ORDER BY j.posicao
```
- **`COUNT(DISTINCT j.id)`**: quantos jogadores diferentes há na posição. Sem o `DISTINCT`, cada jogador seria contado uma vez por partida, por causa do `JOIN`.
- **`COUNT(e.nota)`**: total de participações (só as que têm nota).
- A nota média é a média de **todas as atuações** da posição, não a média das médias dos jogadores.

### R11: jogadores regulares (`HAVING`)
```sql
SELECT j.nome, j.posicao, COUNT(e.nota) AS partidas,
       ROUND(AVG(e.nota), 2) AS nota_media
FROM jogadores j
JOIN estat_jogadores e ON e.Jid = j.id
WHERE e.nota IS NOT NULL
GROUP BY j.id, j.nome, j.posicao
HAVING COUNT(e.nota) >= %s AND MIN(e.nota) >= %s
ORDER BY nota_media DESC, partidas DESC
```
- **Definição de regular:** jogou pelo menos *N* partidas e **nunca** teve nota abaixo do mínimo.
- O **`WHERE`** filtra **linhas antes** de agrupar: só atuações reais.
- O **`HAVING`** filtra **grupos depois** de agrupar: só os jogadores cujo `COUNT` e `MIN` atendem aos parâmetros. Esse é o uso clássico de `HAVING`, porque `MIN(e.nota)` não pode aparecer no `WHERE`.

### R12: aproveitamento com e sem um jogador (`EXISTS` / `NOT EXISTS` + `UNION ALL`)
```sql
SELECT 'Com o jogador' AS situacao,
       COUNT(*) AS jogos,
       COALESCE(SUM(g.resultado = 'vitoria'), 0) AS vitorias,
       ROUND(100 * AVG(g.resultado = 'vitoria'), 1) AS aproveitamento
FROM jogos g
WHERE EXISTS (SELECT 1 FROM estat_jogadores e
              WHERE e.num_semana = g.num_semana
                AND e.numero_jogo = g.numero_jogo
                AND e.Jid = %s AND e.nota IS NOT NULL)
UNION ALL
SELECT 'Sem o jogador', COUNT(*),
       COALESCE(SUM(g.resultado = 'vitoria'), 0),
       ROUND(100 * AVG(g.resultado = 'vitoria'), 1)
FROM jogos g
WHERE NOT EXISTS (SELECT 1 FROM estat_jogadores e
                  WHERE e.num_semana = g.num_semana
                    AND e.numero_jogo = g.numero_jogo
                    AND e.Jid = %s AND e.nota IS NOT NULL)
```
- A **subconsulta correlacionada** (ela usa `g.num_semana` e `g.numero_jogo` da consulta de fora) verifica, para cada jogo, se o jogador **atuou** nele (`nota IS NOT NULL`).
- A primeira parte pega os jogos em que **existe** atuação dele; a segunda, os jogos em que **não existe**.
- **`AVG(resultado = 'vitoria')`**: a média de valores 0/1 é a **proporção de vitórias**. Multiplicada por 100, vira o aproveitamento em %.
- O **`UNION ALL`** junta as duas linhas num resultado só. É `ALL` porque as linhas são sempre diferentes, então não precisa gastar tempo removendo duplicatas.
- O id do jogador é passado **duas vezes** na tupla (um `%s` em cada parte): `(jogador_id, jogador_id)`.

### R13: histórico de um jogador por WL
```sql
SELECT num_semana, partidas_jogadas, gols, assistencias, nota_media
FROM estat_jogadores_semana
WHERE Jid = %s
ORDER BY num_semana
```
Uma linha por WL em que o jogador estava no elenco. Se ele estava no elenco mas não jogou, aparece com 0 partidas e nota `NULL`.

---

## 9. Como os erros do banco chegam ao usuário

Muitas regras são garantidas **pelo próprio MySQL** e não apenas pela interface. Quando uma regra é violada, o driver levanta uma exceção com o **código de erro do MySQL** (`erro.errno`), e a interface mostra uma mensagem adequada:

| Código | Significado | Exemplo no sistema |
|---|---|---|
| **1062** | Chave duplicada (PK ou UNIQUE) | Jogador com nome repetido, WL ou jogo já existente |
| **1451** | Linha referenciada por uma FK | Excluir um jogador que já jogou: o app oferece desativar |
| **3819** | `CHECK` violado | Overall 120, posse 130%, 3 x 1 marcado como derrota, nota 11 |
| **1045 / 1049 / outros de conexão** | Senha errada / banco inexistente / servidor fora | Viram `ErroConexao`, com a mensagem da seção 1.2 |

A interface também valida os dados antes de enviar, para dar mensagens mais claras. Mesmo assim, **a palavra final é sempre do banco**: um dado inválido não entra nem se a validação da tela falhar.

---

## 10. Mapa: onde cada consulta aparece no sistema

| Tela | Consultas |
|---|---|
| **Cadastro** | T1, T3, J1 |
| **Meu Time** | T1, T2, J2, R4, R5, R6, R10, R11 |
| **Janela do jogador** | J4, J5, J6/J7, R12, R13 |
| **Weekend League** (menu, WL e histórico) | S1, S2, S3, S4, J3, P1/P2, P3, R1, R2, R7 |
| **Janela da partida** | P2, P4, P5, P6, P7 |
| **Estatísticas** | S2, R1, R2, R3, R8, R9 |
| **Evolução** | R2, R4, R5, R6 |
| **Abertura do programa** | `SHOW DATABASES`, script `01_criar_banco.sql`, T2, J2 |
