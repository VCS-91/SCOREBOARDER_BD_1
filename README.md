# FUT SCOREMATCH

**Sistema para acompanhamento de estatísticas da Weekend League do EA SPORTS FC**

Projeto de Implementação da disciplina **CSI602 – Banco de Dados I** (DECSI / ICEA / UFOP).

| | |
|---|---|
| **Desenvolvimento** | _Nome completo_ – Matrícula _XX.X.XXXX_ |
| **Linguagem** | Python 3 (interface desktop com CustomTkinter) |
| **SGBD** | MySQL 8.0 |
| **Acesso ao banco** | SQL escrito à mão, enviado pelo driver `mysql-connector-python` (sem ORM) |

---

## 1. Sobre o projeto

A **Weekend League (WL)** é o modo competitivo semanal do Ultimate Team no EA SPORTS FC: a cada fim de semana o jogador disputa até 15 partidas online e é recompensado conforme o número de vitórias. O jogo mostra apenas o resultado de cada partida e não guarda nenhum histórico entre semanas.

O FUT SCOREMATCH resolve isso. O usuário cadastra o seu time e o seu elenco e, a cada WL, registra as partidas e o desempenho de cada jogador em campo. A partir desses dados, o sistema calcula as estatísticas do time e dos jogadores, compara semanas e mostra a evolução ao longo do tempo. Exemplos: melhor e pior WL, artilheiros, notas médias, desempenho por posição e o aproveitamento do time com e sem um jogador.

## 2. Requisitos (regras de negócio)

**Time e elenco**

- **RN01.** O sistema registra **um único time**, o do usuário. O time é identificado pelo **nome**, que não pode ser alterado depois do cadastro, e tem uma **formação tática** que pode ser trocada a qualquer momento.
- **RN02.** Cada **jogador** do elenco tem identificador próprio (8 caracteres gerados pelo sistema), **nome único**, **overall de 1 a 99** e **posição** de uma lista fixa (GOL, LD, ZAG, LE, VOL, MC, MEI, MD, ME, PD, PE, ATA).
- **RN03.** Um jogador pode ser **ativo** ou **inativo**. Só os ativos participam das próximas partidas. O inativo mantém todo o histórico.
- **RN04.** Um jogador que **já jogou alguma partida não pode ser excluído**, porque isso apagaria o histórico; ele só pode ser desativado. Quem nunca entrou em campo pode ser excluído.

**Weekend League e partidas**

- **RN05.** Cada **Weekend League** é identificada pelo **número da semana** (≥ 1), há uma por semana, e ela pertence ao time.
- **RN06.** Cada WL tem **no máximo 15 partidas**, numeradas de 1 a 15. Só são registradas partidas que realmente aconteceram.
- **RN07.** De cada partida são guardados o **nome do adversário** (nada mais sobre o oponente), **gols feitos e sofridos**, **posse de bola** (0 a 100%), **finalizações**, **finalizações no alvo** (no máximo o total de finalizações) e o **resultado** (vitória ou derrota).
- **RN08.** Não existe empate na WL: um empate no tempo normal é decidido na prorrogação ou nos pênaltis. Por isso o placar pode terminar igual, mas, **se o placar for diferente, o resultado precisa ser coerente com ele**.
- **RN09.** Ao registrar uma partida, **todos os jogadores ativos** ganham automaticamente uma participação "não jogou". Quem entrou em campo recebe **gols, assistências e nota (0 a 10)**. Uma participação tem os três valores preenchidos ou os três vazios.
- **RN10.** Excluir uma WL apaga as partidas e as participações dela. Excluir uma partida apaga as participações dela.

**Estatísticas**

- **RN11.** As estatísticas do time e dos jogadores **não são digitadas**: são **calculadas pelo banco** a partir das partidas. Entre elas: % de vitórias, médias de gols, posse média, precisão de finalização, totais, partidas jogadas, gols, assistências e nota média.
- **RN12.** O sistema oferece estas consultas:
  - resumo geral e por WL;
  - rankings de artilheiros, assistências e notas (geral e por WL);
  - melhor e pior WL;
  - desempenho por posição;
  - jogadores regulares;
  - aproveitamento do time com e sem um jogador;
  - histórico de um jogador por WL.

## 3. Modelo conceitual (Diagrama ER)

Os diagramas ficam na pasta `diagramas/`.

## 4. Modelo lógico (mapeamento conceitual → relacional)

Notação: `PK` = chave primária, `FK` = chave estrangeira (`coluna → tabela(coluna)`).

```
time            (nome, formacao)
                  PK: nome

jogadores       (id, nome, overall, posicao, ativo, Tnome)
                  PK: id
                  FK: Tnome → time(nome)
                  UNIQUE: nome

weekend_league  (num_semana, Tnome)
                  PK: num_semana
                  FK: Tnome → time(nome)

jogos           (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                 posse, finalizacoes, finalizacoes_no_alvo, resultado)
                  PK: (num_semana, numero_jogo)
                  FK: num_semana → weekend_league(num_semana)   ON DELETE CASCADE

estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota)
                  PK: (Jid, num_semana, numero_jogo)
                  FK: Jid → jogadores(id)
                  FK: (num_semana, numero_jogo) → jogos(num_semana, numero_jogo)   ON DELETE CASCADE
```

Decisões do mapeamento:

- **possui** (time 1:N jogadores) e **joga_a** (time 1:N weekend_league) viram a chave estrangeira `Tnome` no lado N.
- **jogos** é **entidade fraca** de `weekend_league` (relacionamento **acontecem**). A chave é a da WL somada ao número do jogo, e a exclusão é em cascata.
- **geram** (jogadores N:M jogos) vira a tabela **estat_jogadores**, com chave composta pelas chaves das duas entidades e os atributos do relacionamento (gols, assistências, nota).
- **estat_time**, que no modelo conceitual é um atributo derivado do time, **não virou tabela**. Os valores são calculados por **views**, para nunca ficarem desatualizados:
  - `estat_time`: estatísticas do time em todas as WLs;
  - `estat_time_semana`: as mesmas estatísticas por WL;
  - `estat_jogadores_total`: totais de cada jogador;
  - `estat_jogadores_semana`: totais de cada jogador por WL.
- As regras de negócio são garantidas pelo próprio banco:
  - **CHECKs**: overall, número da semana, número do jogo de 1 a 15, posse, finalizações no alvo, coerência do resultado, faixa da nota e regra "jogou / não jogou";
  - **UNIQUE**: nome do jogador;
  - **trigger** `trg_preencher_participacoes`: aplica a RN09.

A explicação de cada consulta e de cada parte do código que fala com o banco está em **[DOCUMENTACAO_BANCO.md](DOCUMENTACAO_BANCO.md)**.

## 5. Como executar

### Requisitos

- **Python 3.10 ou superior** (desenvolvido no 3.14)
- **MySQL Server 8.0.19 ou superior**

### Passo a passo

1. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```
2. Copie `config.exemplo.ini`, renomeie a cópia para **`config.ini`** e preencha o usuário e a senha do seu MySQL. Mantenha o nome do banco (`futscoreboarder_academico`).
3. Execute:
   ```
   python app.py
   ```
   Na primeira execução, se o banco não existir, **o próprio app cria tudo** (tabelas, restrições, trigger e views) executando `sql/01_criar_banco.sql`.
4. (Opcional) Para começar com dados de exemplo, execute também o `sql/02_povoar_banco.sql`.

A tecla **ESC** tira o app da tela cheia.

### Gerar o executável (opcional)

```
pip install pyinstaller
pyinstaller --onefile --noconsole --icon=logo.ico app.py
```

Coloque ao lado do `.exe`, dentro de `dist/`:
- o `config.ini`;
- a pasta `sql/`;
- o `logo.ico`.

## 6. Estrutura do projeto

```
app.py                  interface (telas, formulários, gráficos)
database.py             TODAS as consultas SQL do sistema e as funções que as executam
conexao.py              conexão com o MySQL e execução dos scripts .sql
sql/01_criar_banco.sql  criação do banco: tabelas, restrições, trigger e views
sql/02_povoar_banco.sql povoamento com dados de exemplo
config.exemplo.ini      modelo do arquivo de conexão (o config.ini real não vai para o GitHub)
logo.ico                logo do app
subir_github.bat        envia o projeto para o GitHub com dois cliques
DOCUMENTACAO_BANCO.md   explicação do código de banco de dados
```

## 7. Subir para o GitHub

1. Crie um repositório **vazio** no GitHub (sem README).
2. Dê dois cliques em **`subir_github.bat`**.
3. Na primeira vez, cole a URL do repositório quando o arquivo pedir. Nas próximas, ele só pede a mensagem do commit.

O `config.ini` está no `.gitignore` e **nunca** é enviado, porque guarda a sua senha.
