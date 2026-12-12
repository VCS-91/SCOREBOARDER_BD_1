CREATE DATABASE IF NOT EXISTS futscoreboarder_academico
    DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;

USE futscoreboarder_academico;

CREATE TABLE time (
    nome     VARCHAR(50) NOT NULL,
    formacao VARCHAR(15) NOT NULL,
    PRIMARY KEY (nome)
);

CREATE TABLE jogadores (
    id      CHAR(8)          NOT NULL,
    nome    VARCHAR(60)      NOT NULL,
    overall TINYINT UNSIGNED NOT NULL,
    posicao ENUM('GOL','LD','ZAG','LE','VOL','MC','MEI','MD','ME','PD','PE','ATA') NOT NULL,
    ativo   BOOLEAN          NOT NULL DEFAULT TRUE,
    Tnome   VARCHAR(50)      NOT NULL,
    PRIMARY KEY (id),
    CONSTRAINT uq_nome_jogador UNIQUE (nome),
    CONSTRAINT fk_possui FOREIGN KEY (Tnome) REFERENCES time (nome),
    CONSTRAINT ck_overall CHECK (overall BETWEEN 1 AND 99)
);

CREATE TABLE weekend_league (
    num_semana INT         NOT NULL,
    Tnome      VARCHAR(50) NOT NULL,
    PRIMARY KEY (num_semana),
    CONSTRAINT fk_joga_a FOREIGN KEY (Tnome) REFERENCES time (nome),
    CONSTRAINT ck_num_semana CHECK (num_semana >= 1)
);

CREATE TABLE jogos (
    num_semana           INT              NOT NULL,
    numero_jogo          TINYINT UNSIGNED NOT NULL,
    adversario           VARCHAR(50)      DEFAULT NULL,
    gols_feitos          TINYINT UNSIGNED NOT NULL,
    gols_sofridos        TINYINT UNSIGNED NOT NULL,
    posse                TINYINT UNSIGNED NOT NULL,
    finalizacoes         TINYINT UNSIGNED NOT NULL,
    finalizacoes_no_alvo TINYINT UNSIGNED NOT NULL,
    resultado            ENUM('vitoria','derrota') NOT NULL,
    PRIMARY KEY (num_semana, numero_jogo),
    CONSTRAINT fk_acontecem FOREIGN KEY (num_semana)
        REFERENCES weekend_league (num_semana) ON DELETE CASCADE,
    CONSTRAINT ck_numero_jogo CHECK (numero_jogo BETWEEN 1 AND 15),
    CONSTRAINT ck_posse CHECK (posse <= 100),
    CONSTRAINT ck_finalizacoes CHECK (finalizacoes_no_alvo <= finalizacoes),
    CONSTRAINT ck_resultado CHECK (
        gols_feitos = gols_sofridos
        OR (gols_feitos > gols_sofridos) = (resultado = 'vitoria'))
);

CREATE TABLE estat_jogadores (
    Jid          CHAR(8)          NOT NULL,
    num_semana   INT              NOT NULL,
    numero_jogo  TINYINT UNSIGNED NOT NULL,
    gols         TINYINT UNSIGNED DEFAULT NULL,
    assistencias TINYINT UNSIGNED DEFAULT NULL,
    nota         DECIMAL(3,1)     DEFAULT NULL,
    PRIMARY KEY (Jid, num_semana, numero_jogo),
    CONSTRAINT fk_geram_jogadores FOREIGN KEY (Jid) REFERENCES jogadores (id),
    CONSTRAINT fk_geram_jogos FOREIGN KEY (num_semana, numero_jogo)
        REFERENCES jogos (num_semana, numero_jogo) ON DELETE CASCADE,
    CONSTRAINT ck_nota CHECK (nota BETWEEN 0 AND 10),
    CONSTRAINT ck_jogou CHECK (
        (nota IS NULL) = (gols IS NULL)
        AND (nota IS NULL) = (assistencias IS NULL))
);

DELIMITER $$

CREATE TRIGGER trg_preencher_participacoes
AFTER INSERT ON jogos
FOR EACH ROW
BEGIN
    INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo)
    SELECT id, NEW.num_semana, NEW.numero_jogo
    FROM jogadores
    WHERE ativo = TRUE;
END$$

DELIMITER ;

CREATE OR REPLACE VIEW estat_time AS
SELECT t.nome,
       ROUND(100 * SUM(g.resultado = 'vitoria') / NULLIF(COUNT(g.numero_jogo), 0), 1) AS porcent_vitorias,
       ROUND(AVG(g.posse), 1) AS media_posse,
       ROUND(AVG(g.gols_feitos), 2) AS media_feitos,
       ROUND(AVG(g.gols_sofridos), 2) AS media_sofridos,
       ROUND(100 * SUM(g.finalizacoes_no_alvo) / NULLIF(SUM(g.finalizacoes), 0), 1) AS precisao_finali,
       COALESCE(SUM(g.gols_sofridos), 0) AS total_sofridos,
       COALESCE(SUM(g.gols_feitos), 0) AS total_feitos,
       COUNT(g.numero_jogo) AS jogos,
       COALESCE(SUM(g.resultado = 'vitoria'), 0) AS vitorias,
       COALESCE(SUM(g.resultado = 'derrota'), 0) AS derrotas
FROM time t
LEFT JOIN weekend_league w ON w.Tnome = t.nome
LEFT JOIN jogos g ON g.num_semana = w.num_semana
GROUP BY t.nome;

CREATE OR REPLACE VIEW estat_time_semana AS
SELECT num_semana,
       ROUND(100 * SUM(resultado = 'vitoria') / COUNT(*), 1) AS porcent_vitorias,
       ROUND(AVG(posse), 1) AS media_posse,
       ROUND(AVG(gols_feitos), 2) AS media_feitos,
       ROUND(AVG(gols_sofridos), 2) AS media_sofridos,
       ROUND(100 * SUM(finalizacoes_no_alvo) / NULLIF(SUM(finalizacoes), 0), 1) AS precisao_finali,
       SUM(gols_sofridos) AS total_sofridos,
       SUM(gols_feitos) AS total_feitos,
       COUNT(*) AS jogos,
       SUM(resultado = 'vitoria') AS vitorias,
       SUM(resultado = 'derrota') AS derrotas
FROM jogos
GROUP BY num_semana;

CREATE OR REPLACE VIEW estat_jogadores_total AS
SELECT j.id AS Jid, j.nome, j.posicao, j.ativo,
       COUNT(e.nota) AS partidas_jogadas,
       COALESCE(SUM(e.gols), 0) AS gols,
       COALESCE(SUM(e.assistencias), 0) AS assistencias,
       ROUND(AVG(e.nota), 2) AS nota_media
FROM jogadores j
LEFT JOIN estat_jogadores e ON e.Jid = j.id
GROUP BY j.id, j.nome, j.posicao, j.ativo;

CREATE OR REPLACE VIEW estat_jogadores_semana AS
SELECT j.id AS Jid, j.nome, j.posicao, e.num_semana,
       COUNT(e.nota) AS partidas_jogadas,
       COALESCE(SUM(e.gols), 0) AS gols,
       COALESCE(SUM(e.assistencias), 0) AS assistencias,
       ROUND(AVG(e.nota), 2) AS nota_media
FROM jogadores j
JOIN estat_jogadores e ON e.Jid = j.id
GROUP BY j.id, j.nome, j.posicao, e.num_semana;
