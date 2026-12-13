import mysql.connector

import conexao

ErroBanco = mysql.connector.Error
ErroIntegridade = mysql.connector.IntegrityError
ErroConexao = conexao.ErroConexao

SCRIPT_CRIACAO = "01_criar_banco.sql"
SCRIPT_POVOAMENTO = "02_povoar_banco.sql"


def _verificar(codigo: str, sql: str) -> str:
    if "COLE AQUI" in sql or not sql.strip():
        raise NotImplementedError(
            f"A consulta {codigo} ainda não foi colada em database.py."
        )
    return sql


def _executar(codigo: str, sql: str, params: tuple = ()) -> int:
    sql = _verificar(codigo, sql)
    conn = conexao.conectar()
    try:
        cursor = conn.cursor()
        cursor.execute(sql, params)
        conn.commit()
        return cursor.rowcount
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        conn.close()


def _consultar(codigo: str, sql: str, params: tuple = ()) -> list:
    sql = _verificar(codigo, sql)
    conn = conexao.conectar()
    try:
        cursor = conn.cursor()
        cursor.execute(sql, params)
        return cursor.fetchall()
    finally:
        conn.close()


def _consultar_um(codigo: str, sql: str, params: tuple = ()):
    linhas = _consultar(codigo, sql, params)
    return linhas[0] if linhas else None


def iniciar_banco() -> None:
    if not conexao.banco_existe():
        conexao.executar_script(SCRIPT_CRIACAO)
        conexao.executar_script(SCRIPT_POVOAMENTO)
    conexao.conectar().close()


SQL_T1 = """
INSERT INTO time (nome, formacao)
VALUES (%s, %s)
"""

SQL_T2 = """
SELECT nome, formacao
FROM time
LIMIT 1
"""

SQL_T3 = """
UPDATE time
SET formacao = %s
WHERE nome = %s
"""


def cadastrar_time(nome: str, formacao: str) -> None:
    _executar("T1", SQL_T1, (nome, formacao))


def buscar_time():
    return _consultar_um("T2", SQL_T2)


def atualizar_formacao(nome_time: str, formacao: str) -> None:
    _executar("T3", SQL_T3, (formacao, nome_time))


SQL_J1 = """
INSERT INTO jogadores (id, nome, overall, posicao, Tnome)
VALUES (%s, %s, %s, %s, %s)
"""

SQL_J2 = """
SELECT id, nome, overall, posicao, ativo
FROM jogadores
ORDER BY ativo DESC, posicao, overall DESC, nome
"""

SQL_J3 = """
SELECT id, nome, overall, posicao
FROM jogadores
WHERE ativo = TRUE
ORDER BY posicao, overall DESC, nome
"""

SQL_J4 = """
UPDATE jogadores
SET overall = %s, posicao = %s
WHERE id = %s
"""

SQL_J5 = """
UPDATE jogadores
SET ativo = %s
WHERE id = %s
"""

SQL_J6 = """
DELETE FROM estat_jogadores
WHERE Jid = %s AND nota IS NULL
"""

SQL_J7 = """
DELETE FROM jogadores
WHERE id = %s
"""


def cadastrar_jogador(id_jogador: str, nome: str, overall: int,
                      posicao: str, nome_time: str) -> None:
    _executar("J1", SQL_J1, (id_jogador, nome, overall, posicao, nome_time))


def listar_jogadores() -> list:
    return _consultar("J2", SQL_J2)


def listar_jogadores_ativos() -> list:
    return _consultar("J3", SQL_J3)


def atualizar_jogador(id_jogador: str, overall: int, posicao: str) -> None:
    _executar("J4", SQL_J4, (overall, posicao, id_jogador))


def definir_ativo(id_jogador: str, ativo: bool) -> None:
    _executar("J5", SQL_J5, (ativo, id_jogador))


def excluir_jogador(id_jogador: str) -> None:
    sql_j6 = _verificar("J6", SQL_J6)
    sql_j7 = _verificar("J7", SQL_J7)
    conn = conexao.conectar()
    try:
        cursor = conn.cursor()
        cursor.execute(sql_j6, (id_jogador,))
        cursor.execute(sql_j7, (id_jogador,))
        conn.commit()
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        conn.close()


SQL_S1 = """
INSERT INTO weekend_league (num_semana, Tnome)
VALUES (%s, %s)
"""

SQL_S2 = """
SELECT num_semana
FROM weekend_league
ORDER BY num_semana
"""

SQL_S3 = """
DELETE FROM weekend_league
WHERE num_semana = %s
"""

SQL_S4 = """
SELECT COALESCE(MAX(numero_jogo), 0) + 1
FROM jogos
WHERE num_semana = %s
"""


def cadastrar_semana(num_semana: int, nome_time: str) -> None:
    _executar("S1", SQL_S1, (num_semana, nome_time))


def listar_semanas() -> list:
    return [linha[0] for linha in _consultar("S2", SQL_S2)]


def excluir_semana(num_semana: int) -> None:
    _executar("S3", SQL_S3, (num_semana,))


def proximo_numero_jogo(num_semana: int) -> int:
    return _consultar_um("S4", SQL_S4, (num_semana,))[0]


SQL_P1 = """
INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos,
                   gols_sofridos, posse, finalizacoes,
                   finalizacoes_no_alvo, resultado)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

SQL_P2 = """
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols,
                             assistencias, nota)
VALUES (%s, %s, %s, %s, %s, %s) AS novo
ON DUPLICATE KEY UPDATE
    gols = novo.gols,
    assistencias = novo.assistencias,
    nota = novo.nota
"""

SQL_P3 = """
SELECT numero_jogo, adversario, gols_feitos, gols_sofridos, posse,
       finalizacoes, finalizacoes_no_alvo, resultado
FROM jogos
WHERE num_semana = %s
ORDER BY numero_jogo
"""

SQL_P4 = """
UPDATE jogos
SET adversario = %s, gols_feitos = %s, gols_sofridos = %s, posse = %s,
    finalizacoes = %s, finalizacoes_no_alvo = %s, resultado = %s
WHERE num_semana = %s AND numero_jogo = %s
"""

SQL_P5 = """
DELETE FROM jogos
WHERE num_semana = %s AND numero_jogo = %s
"""

SQL_P6 = """
SELECT e.Jid, j.nome, j.posicao, e.gols, e.assistencias, e.nota
FROM estat_jogadores e
JOIN jogadores j ON j.id = e.Jid
WHERE e.num_semana = %s AND e.numero_jogo = %s
ORDER BY e.nota IS NULL, j.posicao, j.nome
"""

SQL_P7 = """
UPDATE estat_jogadores
SET gols = NULL, assistencias = NULL, nota = NULL
WHERE Jid = %s AND num_semana = %s AND numero_jogo = %s
"""


def registrar_partida_completa(num_semana: int, numero_jogo: int,
                               adversario: str, gols_feitos: int,
                               gols_sofridos: int, posse: int,
                               finalizacoes: int, finalizacoes_no_alvo: int,
                               resultado: str, participacoes: list) -> None:
    sql_p1 = _verificar("P1", SQL_P1)
    sql_p2 = _verificar("P2", SQL_P2)
    conn = conexao.conectar()
    try:
        cursor = conn.cursor()
        cursor.execute(
            sql_p1,
            (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
             posse, finalizacoes, finalizacoes_no_alvo, resultado),
        )
        for jogador_id, gols, assistencias, nota in participacoes:
            cursor.execute(
                sql_p2,
                (jogador_id, num_semana, numero_jogo, gols, assistencias, nota),
            )
        conn.commit()
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        conn.close()


def lancar_estatistica(jogador_id: str, num_semana: int, numero_jogo: int,
                       gols: int, assistencias: int, nota: float) -> None:
    _executar("P2", SQL_P2,
              (jogador_id, num_semana, numero_jogo, gols, assistencias, nota))


def listar_partidas_semana(num_semana: int) -> list:
    return _consultar("P3", SQL_P3, (num_semana,))


def atualizar_partida(num_semana: int, numero_jogo: int, adversario: str,
                      gols_feitos: int, gols_sofridos: int, posse: int,
                      finalizacoes: int, finalizacoes_no_alvo: int,
                      resultado: str) -> None:
    _executar("P4", SQL_P4,
              (adversario, gols_feitos, gols_sofridos, posse, finalizacoes,
               finalizacoes_no_alvo, resultado, num_semana, numero_jogo))


def excluir_partida(num_semana: int, numero_jogo: int) -> None:
    _executar("P5", SQL_P5, (num_semana, numero_jogo))


def estatisticas_da_partida(num_semana: int, numero_jogo: int) -> list:
    return _consultar("P6", SQL_P6, (num_semana, numero_jogo))


def marcar_nao_jogou(jogador_id: str, num_semana: int, numero_jogo: int) -> None:
    _executar("P7", SQL_P7, (jogador_id, num_semana, numero_jogo))


SQL_R1 = """
SELECT num_semana, porcent_vitorias, media_posse, media_feitos,
       media_sofridos, precisao_finali, total_sofridos, total_feitos,
       jogos, vitorias, derrotas
FROM estat_time_semana
WHERE num_semana = %s
"""

SQL_R2 = """
SELECT num_semana, porcent_vitorias, media_posse, media_feitos,
       media_sofridos, precisao_finali, total_sofridos, total_feitos,
       jogos, vitorias, derrotas
FROM estat_time_semana
ORDER BY num_semana
"""

SQL_R3 = """
SELECT nome, porcent_vitorias, media_posse, media_feitos,
       media_sofridos, precisao_finali, total_sofridos, total_feitos,
       jogos, vitorias, derrotas
FROM estat_time
LIMIT 1
"""

SQL_R4 = """
SELECT nome, posicao, partidas_jogadas, gols, assistencias, nota_media
FROM estat_jogadores_total
WHERE partidas_jogadas > 0
ORDER BY gols DESC, assistencias DESC, nota_media DESC, nome
"""

SQL_R5 = """
SELECT nome, posicao, partidas_jogadas, gols, assistencias, nota_media
FROM estat_jogadores_total
WHERE partidas_jogadas > 0
ORDER BY assistencias DESC, gols DESC, nota_media DESC, nome
"""

SQL_R6 = """
SELECT nome, posicao, partidas_jogadas, gols, assistencias, nota_media
FROM estat_jogadores_total
WHERE partidas_jogadas >= %s
ORDER BY nota_media DESC, partidas_jogadas DESC, nome
"""

SQL_R7 = """
SELECT nome, posicao, partidas_jogadas, gols, assistencias, nota_media
FROM estat_jogadores_semana
WHERE num_semana = %s AND partidas_jogadas > 0
ORDER BY nota_media DESC, gols DESC, nome
"""

SQL_R8 = """
SELECT num_semana, jogos, vitorias, derrotas, porcent_vitorias
FROM estat_time_semana
WHERE (vitorias, porcent_vitorias) = (
    SELECT vitorias, porcent_vitorias
    FROM estat_time_semana
    ORDER BY vitorias DESC, porcent_vitorias DESC
    LIMIT 1)
ORDER BY num_semana
"""

SQL_R9 = """
SELECT num_semana, jogos, vitorias, derrotas, porcent_vitorias
FROM estat_time_semana
WHERE (vitorias, porcent_vitorias) = (
    SELECT vitorias, porcent_vitorias
    FROM estat_time_semana
    ORDER BY vitorias ASC, porcent_vitorias ASC
    LIMIT 1)
ORDER BY num_semana
"""

SQL_R10 = """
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
"""

SQL_R11 = """
SELECT j.nome, j.posicao, COUNT(e.nota) AS partidas,
       ROUND(AVG(e.nota), 2) AS nota_media
FROM jogadores j
JOIN estat_jogadores e ON e.Jid = j.id
WHERE e.nota IS NOT NULL
GROUP BY j.id, j.nome, j.posicao
HAVING COUNT(e.nota) >= %s AND MIN(e.nota) >= %s
ORDER BY nota_media DESC, partidas DESC
"""

SQL_R12 = """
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
SELECT 'Sem o jogador',
       COUNT(*),
       COALESCE(SUM(g.resultado = 'vitoria'), 0),
       ROUND(100 * AVG(g.resultado = 'vitoria'), 1)
FROM jogos g
WHERE NOT EXISTS (SELECT 1 FROM estat_jogadores e
                  WHERE e.num_semana = g.num_semana
                    AND e.numero_jogo = g.numero_jogo
                    AND e.Jid = %s AND e.nota IS NOT NULL)
"""

SQL_R13 = """
SELECT num_semana, partidas_jogadas, gols, assistencias, nota_media
FROM estat_jogadores_semana
WHERE Jid = %s
ORDER BY num_semana
"""


def resumo_semana(num_semana: int):
    return _consultar_um("R1", SQL_R1, (num_semana,))


def resumo_todas_semanas() -> list:
    return _consultar("R2", SQL_R2)


def resumo_geral():
    return _consultar_um("R3", SQL_R3)


def ranking_artilheiros() -> list:
    return _consultar("R4", SQL_R4)


def ranking_assistencias() -> list:
    return _consultar("R5", SQL_R5)


def ranking_notas(minimo_partidas: int = 1) -> list:
    return _consultar("R6", SQL_R6, (minimo_partidas,))


def ranking_semana(num_semana: int) -> list:
    return _consultar("R7", SQL_R7, (num_semana,))


def melhor_semana() -> list:
    return _consultar("R8", SQL_R8)


def pior_semana() -> list:
    return _consultar("R9", SQL_R9)


def desempenho_por_posicao() -> list:
    return _consultar("R10", SQL_R10)


def jogadores_regulares(minimo_partidas: int, nota_minima: float) -> list:
    return _consultar("R11", SQL_R11, (minimo_partidas, nota_minima))


def aproveitamento_com_sem(jogador_id: str) -> list:
    return _consultar("R12", SQL_R12, (jogador_id, jogador_id))


def historico_jogador(jogador_id: str) -> list:
    return _consultar("R13", SQL_R13, (jogador_id,))
