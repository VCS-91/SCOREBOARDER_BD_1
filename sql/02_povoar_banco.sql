USE futscoreboarder_academico;

INSERT INTO time (nome, formacao) VALUES ('Fúria Monlevade FC', '4-2-3-1');

INSERT INTO jogadores (id, nome, overall, posicao, ativo, Tnome) VALUES
    ('a1f03c9e', 'Rafael Moura', 87, 'GOL', TRUE, 'Fúria Monlevade FC'),
    ('b27d4e10', 'Tiago Brandão', 82, 'GOL', TRUE, 'Fúria Monlevade FC'),
    ('c3e85a21', 'Lucas Amaral', 85, 'LD', TRUE, 'Fúria Monlevade FC'),
    ('d4f96b32', 'Henrique Sales', 84, 'LE', TRUE, 'Fúria Monlevade FC'),
    ('e5a07c43', 'Diego Fontana', 88, 'ZAG', TRUE, 'Fúria Monlevade FC'),
    ('f6b18d54', 'Marcos Peixoto', 86, 'ZAG', TRUE, 'Fúria Monlevade FC'),
    ('07c29e65', 'André Tavares', 83, 'ZAG', TRUE, 'Fúria Monlevade FC'),
    ('18d3af76', 'Gustavo Lemos', 87, 'VOL', TRUE, 'Fúria Monlevade FC'),
    ('29e4b087', 'Felipe Arantes', 85, 'VOL', TRUE, 'Fúria Monlevade FC'),
    ('3af5c198', 'Caio Ventura', 84, 'MC', TRUE, 'Fúria Monlevade FC'),
    ('4b06d2a9', 'Bruno Sarmento', 89, 'MEI', TRUE, 'Fúria Monlevade FC'),
    ('5c17e3ba', 'Igor Medeiros', 83, 'MEI', TRUE, 'Fúria Monlevade FC'),
    ('6d28f4cb', 'Pedro Galvão', 88, 'PE', TRUE, 'Fúria Monlevade FC'),
    ('7e3905dc', 'Vitor Quintela', 87, 'PD', TRUE, 'Fúria Monlevade FC'),
    ('8f4a16ed', 'Leandro Coutinho', 90, 'ATA', TRUE, 'Fúria Monlevade FC'),
    ('905b27fe', 'Mateus Rocha', 84, 'ATA', TRUE, 'Fúria Monlevade FC'),
    ('a16c380f', 'João Pimenta', 81, 'PD', TRUE, 'Fúria Monlevade FC');

INSERT INTO weekend_league (num_semana, Tnome) VALUES (1, 'Fúria Monlevade FC');

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (1, 1, NULL, 1, 2, 52, 11, 6, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 1, 1, 0, 0, 5.5),
    ('c3e85a21', 1, 1, 0, 1, 6.7),
    ('d4f96b32', 1, 1, 0, 0, 6.6),
    ('e5a07c43', 1, 1, 0, 0, 6.1),
    ('f6b18d54', 1, 1, 0, 0, 6.0),
    ('18d3af76', 1, 1, 0, 0, 6.2),
    ('29e4b087', 1, 1, 1, 0, 6.8),
    ('4b06d2a9', 1, 1, 0, 0, 6.0),
    ('6d28f4cb', 1, 1, 0, 0, 6.4),
    ('7e3905dc', 1, 1, 0, 0, 6.3),
    ('8f4a16ed', 1, 1, 0, 0, 6.1),
    ('a16c380f', 1, 1, 0, 0, 6.0)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (1, 2, 'PedrinhoFC', 0, 3, 70, 6, 3, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 1, 2, 0, 0, 5.8),
    ('c3e85a21', 1, 2, 0, 0, 6.8),
    ('d4f96b32', 1, 2, 0, 0, 6.1),
    ('f6b18d54', 1, 2, 0, 0, 5.9),
    ('07c29e65', 1, 2, 0, 0, 4.8),
    ('18d3af76', 1, 2, 0, 0, 6.5),
    ('29e4b087', 1, 2, 0, 0, 5.1),
    ('4b06d2a9', 1, 2, 0, 0, 5.5),
    ('6d28f4cb', 1, 2, 0, 0, 7.6),
    ('a16c380f', 1, 2, 0, 0, 6.5),
    ('8f4a16ed', 1, 2, 0, 0, 6.7),
    ('3af5c198', 1, 2, 0, 0, 5.8),
    ('e5a07c43', 1, 2, 0, 0, 6.4),
    ('5c17e3ba', 1, 2, 0, 0, 5.2)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (1, 3, 'TheWall99', 2, 2, 43, 7, 5, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 1, 3, 0, 0, 6.3),
    ('c3e85a21', 1, 3, 0, 0, 6.3),
    ('d4f96b32', 1, 3, 0, 1, 6.4),
    ('e5a07c43', 1, 3, 0, 0, 6.0),
    ('f6b18d54', 1, 3, 0, 0, 5.4),
    ('18d3af76', 1, 3, 0, 0, 6.4),
    ('29e4b087', 1, 3, 0, 0, 6.5),
    ('4b06d2a9', 1, 3, 0, 0, 5.7),
    ('6d28f4cb', 1, 3, 0, 0, 6.0),
    ('7e3905dc', 1, 3, 0, 0, 7.1),
    ('8f4a16ed', 1, 3, 2, 0, 8.2),
    ('07c29e65', 1, 3, 0, 0, 6.9),
    ('5c17e3ba', 1, 3, 0, 0, 5.9),
    ('3af5c198', 1, 3, 0, 0, 7.7)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (1, 4, 'Mineiro_Gamer', 3, 3, 49, 11, 7, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 1, 4, 0, 0, 6.7),
    ('c3e85a21', 1, 4, 0, 0, 7.6),
    ('d4f96b32', 1, 4, 0, 2, 8.0),
    ('e5a07c43', 1, 4, 0, 0, 6.5),
    ('f6b18d54', 1, 4, 0, 0, 7.0),
    ('18d3af76', 1, 4, 0, 0, 6.2),
    ('29e4b087', 1, 4, 0, 1, 6.8),
    ('4b06d2a9', 1, 4, 1, 0, 9.0),
    ('6d28f4cb', 1, 4, 0, 0, 7.3),
    ('7e3905dc', 1, 4, 0, 0, 7.1),
    ('8f4a16ed', 1, 4, 1, 0, 8.2),
    ('a16c380f', 1, 4, 1, 0, 7.9)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (1, 5, 'LoboGuará10', 2, 3, 56, 11, 4, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 1, 5, 0, 0, 5.6),
    ('c3e85a21', 1, 5, 0, 0, 6.3),
    ('d4f96b32', 1, 5, 0, 0, 6.8),
    ('e5a07c43', 1, 5, 0, 0, 5.9),
    ('f6b18d54', 1, 5, 0, 0, 6.6),
    ('18d3af76', 1, 5, 0, 0, 5.7),
    ('29e4b087', 1, 5, 0, 0, 6.3),
    ('4b06d2a9', 1, 5, 0, 1, 6.5),
    ('6d28f4cb', 1, 5, 0, 0, 5.5),
    ('7e3905dc', 1, 5, 2, 0, 7.2),
    ('8f4a16ed', 1, 5, 0, 0, 6.0),
    ('07c29e65', 1, 5, 0, 0, 7.3)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (1, 6, 'Zé_da_Pelada', 3, 2, 60, 13, 6, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 1, 6, 0, 0, 7.1),
    ('c3e85a21', 1, 6, 0, 0, 6.3),
    ('d4f96b32', 1, 6, 0, 0, 8.0),
    ('e5a07c43', 1, 6, 0, 0, 7.9),
    ('f6b18d54', 1, 6, 0, 0, 6.2),
    ('18d3af76', 1, 6, 0, 0, 6.5),
    ('29e4b087', 1, 6, 0, 0, 6.0),
    ('5c17e3ba', 1, 6, 0, 0, 7.1),
    ('6d28f4cb', 1, 6, 0, 1, 7.5),
    ('a16c380f', 1, 6, 0, 0, 7.2),
    ('905b27fe', 1, 6, 1, 0, 7.7),
    ('8f4a16ed', 1, 6, 2, 0, 7.9),
    ('4b06d2a9', 1, 6, 0, 1, 6.5),
    ('07c29e65', 1, 6, 0, 0, 6.7)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (1, 7, 'Rush_BH', 4, 2, 60, 16, 8, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('b27d4e10', 1, 7, 0, 0, 7.0),
    ('c3e85a21', 1, 7, 0, 0, 6.5),
    ('d4f96b32', 1, 7, 0, 0, 7.6),
    ('e5a07c43', 1, 7, 0, 0, 7.2),
    ('f6b18d54', 1, 7, 0, 0, 7.4),
    ('18d3af76', 1, 7, 0, 0, 7.0),
    ('29e4b087', 1, 7, 0, 0, 6.9),
    ('4b06d2a9', 1, 7, 0, 1, 7.1),
    ('6d28f4cb', 1, 7, 2, 0, 8.8),
    ('a16c380f', 1, 7, 0, 1, 7.0),
    ('8f4a16ed', 1, 7, 2, 0, 8.7),
    ('7e3905dc', 1, 7, 0, 0, 5.6)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (1, 8, 'NoLookPass', 2, 2, 60, 8, 5, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 1, 8, 0, 0, 6.4),
    ('c3e85a21', 1, 8, 0, 0, 6.7),
    ('d4f96b32', 1, 8, 0, 0, 7.3),
    ('e5a07c43', 1, 8, 0, 0, 6.7),
    ('f6b18d54', 1, 8, 0, 0, 7.0),
    ('18d3af76', 1, 8, 0, 1, 8.3),
    ('29e4b087', 1, 8, 0, 0, 7.5),
    ('4b06d2a9', 1, 8, 1, 0, 7.8),
    ('6d28f4cb', 1, 8, 0, 1, 8.3),
    ('7e3905dc', 1, 8, 1, 0, 9.1),
    ('8f4a16ed', 1, 8, 0, 0, 5.8),
    ('a16c380f', 1, 8, 0, 0, 6.5)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (1, 9, 'Tricolor_1902', 1, 0, 50, 11, 3, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 1, 9, 0, 0, 8.5),
    ('c3e85a21', 1, 9, 0, 0, 8.5),
    ('d4f96b32', 1, 9, 0, 0, 6.8),
    ('e5a07c43', 1, 9, 0, 0, 8.1),
    ('f6b18d54', 1, 9, 0, 0, 7.5),
    ('18d3af76', 1, 9, 0, 0, 6.8),
    ('29e4b087', 1, 9, 0, 0, 7.6),
    ('4b06d2a9', 1, 9, 0, 0, 7.6),
    ('6d28f4cb', 1, 9, 0, 0, 6.8),
    ('7e3905dc', 1, 9, 0, 0, 6.4),
    ('905b27fe', 1, 9, 0, 0, 8.0),
    ('3af5c198', 1, 9, 0, 0, 7.1),
    ('8f4a16ed', 1, 9, 1, 0, 7.7),
    ('5c17e3ba', 1, 9, 0, 1, 7.8)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (1, 10, 'Galo_Doido', 0, 1, 70, 5, 3, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 1, 10, 0, 0, 5.1),
    ('c3e85a21', 1, 10, 0, 0, 6.8),
    ('d4f96b32', 1, 10, 0, 0, 5.5),
    ('e5a07c43', 1, 10, 0, 0, 5.9),
    ('f6b18d54', 1, 10, 0, 0, 6.0),
    ('18d3af76', 1, 10, 0, 0, 6.1),
    ('29e4b087', 1, 10, 0, 0, 6.5),
    ('5c17e3ba', 1, 10, 0, 0, 6.7),
    ('6d28f4cb', 1, 10, 0, 0, 6.6),
    ('a16c380f', 1, 10, 0, 0, 5.5),
    ('8f4a16ed', 1, 10, 0, 0, 6.1),
    ('4b06d2a9', 1, 10, 0, 0, 6.3),
    ('07c29e65', 1, 10, 0, 0, 5.9),
    ('3af5c198', 1, 10, 0, 0, 6.0)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (1, 11, 'Raposa_Azul', 1, 2, 47, 4, 2, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 1, 11, 0, 0, 6.8),
    ('c3e85a21', 1, 11, 0, 0, 6.2),
    ('d4f96b32', 1, 11, 0, 0, 6.8),
    ('e5a07c43', 1, 11, 0, 0, 5.9),
    ('f6b18d54', 1, 11, 0, 0, 5.6),
    ('18d3af76', 1, 11, 0, 0, 5.9),
    ('29e4b087', 1, 11, 0, 1, 6.1),
    ('4b06d2a9', 1, 11, 0, 0, 5.8),
    ('6d28f4cb', 1, 11, 0, 0, 5.7),
    ('7e3905dc', 1, 11, 0, 0, 6.1),
    ('8f4a16ed', 1, 11, 1, 0, 6.2),
    ('a16c380f', 1, 11, 0, 0, 6.0),
    ('07c29e65', 1, 11, 0, 0, 6.9)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (1, 12, 'Kenji_Ultra', 0, 1, 50, 11, 5, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 1, 12, 0, 0, 6.2),
    ('c3e85a21', 1, 12, 0, 0, 5.3),
    ('d4f96b32', 1, 12, 0, 0, 6.8),
    ('f6b18d54', 1, 12, 0, 0, 6.5),
    ('07c29e65', 1, 12, 0, 0, 6.2),
    ('18d3af76', 1, 12, 0, 0, 6.5),
    ('29e4b087', 1, 12, 0, 0, 6.5),
    ('5c17e3ba', 1, 12, 0, 0, 6.3),
    ('6d28f4cb', 1, 12, 0, 0, 5.5),
    ('7e3905dc', 1, 12, 0, 0, 6.6),
    ('8f4a16ed', 1, 12, 0, 0, 6.0),
    ('3af5c198', 1, 12, 0, 0, 5.6),
    ('a16c380f', 1, 12, 0, 0, 6.9)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (1, 13, 'DibreiTeu', 2, 5, 57, 11, 4, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('b27d4e10', 1, 13, 0, 0, 5.2),
    ('c3e85a21', 1, 13, 0, 0, 5.6),
    ('d4f96b32', 1, 13, 0, 0, 6.3),
    ('e5a07c43', 1, 13, 0, 1, 7.2),
    ('f6b18d54', 1, 13, 0, 0, 5.9),
    ('18d3af76', 1, 13, 0, 0, 6.4),
    ('29e4b087', 1, 13, 0, 0, 6.6),
    ('5c17e3ba', 1, 13, 0, 0, 7.0),
    ('6d28f4cb', 1, 13, 2, 0, 8.6),
    ('7e3905dc', 1, 13, 0, 1, 6.5),
    ('8f4a16ed', 1, 13, 0, 0, 6.6),
    ('3af5c198', 1, 13, 0, 0, 5.7),
    ('905b27fe', 1, 13, 0, 0, 7.1),
    ('07c29e65', 1, 13, 0, 0, 4.6)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (1, 14, 'CapitãoÁguia', 2, 2, 57, 11, 4, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 1, 14, 0, 0, 6.6),
    ('c3e85a21', 1, 14, 0, 0, 4.8),
    ('d4f96b32', 1, 14, 0, 0, 6.9),
    ('e5a07c43', 1, 14, 0, 0, 6.9),
    ('f6b18d54', 1, 14, 1, 0, 7.9),
    ('18d3af76', 1, 14, 0, 0, 6.1),
    ('29e4b087', 1, 14, 0, 0, 5.9),
    ('4b06d2a9', 1, 14, 0, 0, 6.4),
    ('6d28f4cb', 1, 14, 0, 0, 6.8),
    ('7e3905dc', 1, 14, 1, 0, 7.2),
    ('905b27fe', 1, 14, 0, 0, 6.0),
    ('8f4a16ed', 1, 14, 0, 0, 6.0)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (1, 15, NULL, 2, 1, 52, 12, 7, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 1, 15, 0, 0, 7.0),
    ('c3e85a21', 1, 15, 0, 0, 5.5),
    ('d4f96b32', 1, 15, 0, 0, 6.8),
    ('e5a07c43', 1, 15, 0, 0, 5.2),
    ('f6b18d54', 1, 15, 0, 0, 6.6),
    ('18d3af76', 1, 15, 0, 0, 6.6),
    ('29e4b087', 1, 15, 0, 0, 7.4),
    ('4b06d2a9', 1, 15, 0, 0, 8.0),
    ('6d28f4cb', 1, 15, 0, 0, 7.1),
    ('7e3905dc', 1, 15, 1, 0, 7.8),
    ('8f4a16ed', 1, 15, 1, 0, 7.8),
    ('905b27fe', 1, 15, 0, 0, 6.9),
    ('5c17e3ba', 1, 15, 0, 2, 7.6)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO weekend_league (num_semana, Tnome) VALUES (2, 'Fúria Monlevade FC');

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (2, 1, NULL, 2, 2, 48, 12, 7, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 2, 1, 0, 0, 7.5),
    ('c3e85a21', 2, 1, 0, 0, 7.8),
    ('d4f96b32', 2, 1, 0, 1, 7.3),
    ('f6b18d54', 2, 1, 0, 0, 6.0),
    ('07c29e65', 2, 1, 0, 0, 6.7),
    ('18d3af76', 2, 1, 0, 0, 7.5),
    ('29e4b087', 2, 1, 0, 0, 7.0),
    ('4b06d2a9', 2, 1, 0, 0, 6.8),
    ('6d28f4cb', 2, 1, 0, 0, 6.5),
    ('7e3905dc', 2, 1, 2, 0, 7.9),
    ('8f4a16ed', 2, 1, 0, 0, 7.4),
    ('5c17e3ba', 2, 1, 0, 0, 6.7)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (2, 2, 'OldSchool_R9', 1, 2, 51, 13, 5, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 2, 2, 0, 0, 5.4),
    ('c3e85a21', 2, 2, 0, 0, 5.9),
    ('d4f96b32', 2, 2, 0, 0, 6.0),
    ('e5a07c43', 2, 2, 0, 0, 5.4),
    ('f6b18d54', 2, 2, 0, 0, 6.7),
    ('18d3af76', 2, 2, 0, 0, 6.7),
    ('29e4b087', 2, 2, 0, 0, 6.1),
    ('4b06d2a9', 2, 2, 0, 0, 6.4),
    ('6d28f4cb', 2, 2, 0, 0, 5.9),
    ('7e3905dc', 2, 2, 1, 0, 6.4),
    ('905b27fe', 2, 2, 0, 0, 5.6),
    ('5c17e3ba', 2, 2, 0, 0, 6.9),
    ('07c29e65', 2, 2, 0, 1, 7.0),
    ('3af5c198', 2, 2, 0, 0, 5.8)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (2, 3, 'PivôMaster', 3, 2, 53, 8, 5, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('b27d4e10', 2, 3, 0, 0, 6.9),
    ('c3e85a21', 2, 3, 0, 0, 7.0),
    ('d4f96b32', 2, 3, 0, 2, 7.6),
    ('e5a07c43', 2, 3, 0, 0, 7.4),
    ('f6b18d54', 2, 3, 0, 0, 6.9),
    ('18d3af76', 2, 3, 1, 0, 8.3),
    ('29e4b087', 2, 3, 0, 0, 7.8),
    ('4b06d2a9', 2, 3, 1, 0, 7.9),
    ('6d28f4cb', 2, 3, 0, 1, 6.9),
    ('7e3905dc', 2, 3, 0, 0, 7.2),
    ('8f4a16ed', 2, 3, 1, 0, 7.9),
    ('07c29e65', 2, 3, 0, 0, 6.2)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (2, 4, 'Fenomeno_JM', 2, 1, 58, 13, 6, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 2, 4, 0, 0, 6.8),
    ('c3e85a21', 2, 4, 0, 1, 8.0),
    ('d4f96b32', 2, 4, 1, 0, 7.1),
    ('e5a07c43', 2, 4, 0, 0, 7.2),
    ('f6b18d54', 2, 4, 0, 0, 6.7),
    ('18d3af76', 2, 4, 0, 0, 6.7),
    ('29e4b087', 2, 4, 0, 0, 7.6),
    ('4b06d2a9', 2, 4, 0, 1, 6.3),
    ('6d28f4cb', 2, 4, 0, 0, 7.5),
    ('7e3905dc', 2, 4, 0, 0, 6.8),
    ('8f4a16ed', 2, 4, 1, 0, 8.4),
    ('5c17e3ba', 2, 4, 0, 0, 7.5),
    ('3af5c198', 2, 4, 0, 0, 7.6)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (2, 5, 'Zagueiro_Raiz', 3, 2, 65, 12, 4, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 2, 5, 0, 0, 6.4),
    ('c3e85a21', 2, 5, 0, 0, 7.1),
    ('d4f96b32', 2, 5, 0, 0, 6.0),
    ('e5a07c43', 2, 5, 0, 0, 7.3),
    ('f6b18d54', 2, 5, 0, 0, 7.1),
    ('18d3af76', 2, 5, 0, 0, 6.6),
    ('29e4b087', 2, 5, 0, 0, 6.9),
    ('4b06d2a9', 2, 5, 0, 1, 7.0),
    ('6d28f4cb', 2, 5, 1, 0, 6.5),
    ('a16c380f', 2, 5, 0, 0, 6.9),
    ('8f4a16ed', 2, 5, 1, 0, 7.2),
    ('905b27fe', 2, 5, 1, 0, 7.7),
    ('07c29e65', 2, 5, 0, 0, 6.9)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (2, 6, 'xX_Kaiser_Xx', 3, 2, 58, 12, 7, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 2, 6, 0, 0, 7.5),
    ('c3e85a21', 2, 6, 0, 0, 6.8),
    ('d4f96b32', 2, 6, 0, 0, 7.2),
    ('f6b18d54', 2, 6, 0, 1, 6.9),
    ('07c29e65', 2, 6, 0, 0, 6.9),
    ('18d3af76', 2, 6, 0, 0, 6.7),
    ('29e4b087', 2, 6, 0, 0, 6.7),
    ('4b06d2a9', 2, 6, 0, 0, 7.5),
    ('6d28f4cb', 2, 6, 1, 1, 8.2),
    ('7e3905dc', 2, 6, 1, 0, 8.1),
    ('905b27fe', 2, 6, 1, 0, 8.1),
    ('a16c380f', 2, 6, 0, 0, 7.7),
    ('e5a07c43', 2, 6, 0, 0, 8.1)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (2, 7, 'PedrinhoFC', 2, 2, 48, 10, 6, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 2, 7, 0, 0, 6.1),
    ('c3e85a21', 2, 7, 0, 0, 6.2),
    ('d4f96b32', 2, 7, 0, 0, 5.6),
    ('e5a07c43', 2, 7, 0, 0, 5.7),
    ('f6b18d54', 2, 7, 0, 0, 6.3),
    ('18d3af76', 2, 7, 0, 0, 6.6),
    ('29e4b087', 2, 7, 0, 0, 6.1),
    ('5c17e3ba', 2, 7, 1, 0, 6.3),
    ('6d28f4cb', 2, 7, 0, 0, 6.6),
    ('a16c380f', 2, 7, 0, 1, 7.2),
    ('8f4a16ed', 2, 7, 0, 1, 5.6),
    ('4b06d2a9', 2, 7, 1, 0, 6.9),
    ('905b27fe', 2, 7, 0, 0, 6.2)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (2, 8, 'TheWall99', 6, 1, 54, 12, 10, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('b27d4e10', 2, 8, 0, 0, 6.7),
    ('c3e85a21', 2, 8, 0, 0, 8.1),
    ('d4f96b32', 2, 8, 0, 0, 6.9),
    ('e5a07c43', 2, 8, 0, 0, 6.6),
    ('f6b18d54', 2, 8, 0, 0, 6.2),
    ('18d3af76', 2, 8, 0, 0, 6.4),
    ('29e4b087', 2, 8, 0, 1, 7.1),
    ('4b06d2a9', 2, 8, 0, 2, 9.0),
    ('6d28f4cb', 2, 8, 0, 0, 6.7),
    ('a16c380f', 2, 8, 3, 0, 10.0),
    ('8f4a16ed', 2, 8, 2, 0, 9.2),
    ('905b27fe', 2, 8, 1, 0, 7.8),
    ('07c29e65', 2, 8, 0, 2, 6.2)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (2, 9, 'Mineiro_Gamer', 1, 1, 38, 4, 2, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 2, 9, 0, 0, 5.3),
    ('c3e85a21', 2, 9, 0, 0, 6.8),
    ('d4f96b32', 2, 9, 0, 0, 5.1),
    ('f6b18d54', 2, 9, 0, 0, 6.7),
    ('07c29e65', 2, 9, 0, 0, 6.3),
    ('18d3af76', 2, 9, 0, 0, 6.1),
    ('29e4b087', 2, 9, 0, 0, 5.4),
    ('4b06d2a9', 2, 9, 0, 0, 6.3),
    ('6d28f4cb', 2, 9, 0, 0, 6.1),
    ('a16c380f', 2, 9, 1, 0, 6.7),
    ('8f4a16ed', 2, 9, 0, 0, 6.4),
    ('3af5c198', 2, 9, 0, 0, 5.8),
    ('905b27fe', 2, 9, 0, 0, 6.3),
    ('e5a07c43', 2, 9, 0, 0, 5.4)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (2, 10, 'LoboGuará10', 2, 1, 60, 11, 5, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 2, 10, 0, 0, 7.0),
    ('c3e85a21', 2, 10, 0, 0, 7.5),
    ('d4f96b32', 2, 10, 0, 0, 6.3),
    ('e5a07c43', 2, 10, 0, 0, 7.0),
    ('f6b18d54', 2, 10, 0, 0, 5.9),
    ('18d3af76', 2, 10, 0, 0, 7.6),
    ('29e4b087', 2, 10, 0, 0, 6.7),
    ('4b06d2a9', 2, 10, 0, 1, 7.0),
    ('6d28f4cb', 2, 10, 1, 0, 7.9),
    ('7e3905dc', 2, 10, 1, 0, 7.4),
    ('8f4a16ed', 2, 10, 0, 1, 7.4),
    ('a16c380f', 2, 10, 0, 0, 6.5)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (2, 11, 'Zé_da_Pelada', 3, 1, 42, 11, 5, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 2, 11, 0, 0, 7.4),
    ('c3e85a21', 2, 11, 0, 0, 7.1),
    ('d4f96b32', 2, 11, 1, 0, 7.0),
    ('e5a07c43', 2, 11, 0, 0, 6.7),
    ('f6b18d54', 2, 11, 0, 0, 7.1),
    ('18d3af76', 2, 11, 0, 0, 6.3),
    ('29e4b087', 2, 11, 0, 0, 6.7),
    ('4b06d2a9', 2, 11, 0, 1, 7.4),
    ('6d28f4cb', 2, 11, 0, 0, 6.3),
    ('7e3905dc', 2, 11, 0, 1, 7.6),
    ('8f4a16ed', 2, 11, 0, 0, 6.9),
    ('3af5c198', 2, 11, 0, 0, 7.7),
    ('a16c380f', 2, 11, 2, 0, 8.7)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (2, 12, 'Rush_BH', 4, 3, 60, 10, 6, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 2, 12, 0, 0, 6.5),
    ('c3e85a21', 2, 12, 0, 0, 7.2),
    ('d4f96b32', 2, 12, 0, 0, 7.7),
    ('e5a07c43', 2, 12, 0, 0, 6.5),
    ('f6b18d54', 2, 12, 0, 0, 6.9),
    ('18d3af76', 2, 12, 0, 0, 7.2),
    ('29e4b087', 2, 12, 0, 1, 7.7),
    ('4b06d2a9', 2, 12, 2, 0, 9.2),
    ('6d28f4cb', 2, 12, 1, 1, 8.6),
    ('7e3905dc', 2, 12, 0, 0, 7.7),
    ('905b27fe', 2, 12, 1, 1, 8.4),
    ('07c29e65', 2, 12, 0, 1, 7.7)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (2, 13, 'NoLookPass', 2, 0, 39, 9, 6, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 2, 13, 0, 0, 7.7),
    ('c3e85a21', 2, 13, 0, 0, 6.8),
    ('d4f96b32', 2, 13, 0, 0, 7.8),
    ('e5a07c43', 2, 13, 0, 0, 7.1),
    ('f6b18d54', 2, 13, 0, 0, 7.9),
    ('18d3af76', 2, 13, 0, 0, 7.6),
    ('29e4b087', 2, 13, 0, 0, 6.8),
    ('4b06d2a9', 2, 13, 1, 0, 8.1),
    ('6d28f4cb', 2, 13, 1, 1, 8.7),
    ('7e3905dc', 2, 13, 0, 0, 6.9),
    ('8f4a16ed', 2, 13, 0, 0, 6.7),
    ('a16c380f', 2, 13, 0, 0, 7.0),
    ('905b27fe', 2, 13, 0, 0, 7.1)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (2, 14, NULL, 3, 3, 61, 9, 4, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('b27d4e10', 2, 14, 0, 0, 5.0),
    ('c3e85a21', 2, 14, 0, 0, 5.4),
    ('d4f96b32', 2, 14, 0, 0, 5.9),
    ('e5a07c43', 2, 14, 0, 0, 6.2),
    ('f6b18d54', 2, 14, 0, 0, 6.3),
    ('18d3af76', 2, 14, 1, 0, 7.2),
    ('29e4b087', 2, 14, 0, 0, 5.1),
    ('4b06d2a9', 2, 14, 0, 0, 5.3),
    ('6d28f4cb', 2, 14, 2, 0, 8.1),
    ('7e3905dc', 2, 14, 0, 0, 5.6),
    ('8f4a16ed', 2, 14, 0, 0, 6.9),
    ('07c29e65', 2, 14, 0, 0, 6.1),
    ('5c17e3ba', 2, 14, 0, 2, 6.2)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (2, 15, 'Galo_Doido', 5, 0, 58, 16, 9, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 2, 15, 0, 0, 7.6),
    ('c3e85a21', 2, 15, 0, 0, 7.2),
    ('d4f96b32', 2, 15, 0, 1, 8.7),
    ('e5a07c43', 2, 15, 0, 0, 8.1),
    ('f6b18d54', 2, 15, 0, 1, 8.6),
    ('18d3af76', 2, 15, 2, 0, 8.8),
    ('29e4b087', 2, 15, 0, 0, 7.0),
    ('4b06d2a9', 2, 15, 0, 1, 8.8),
    ('6d28f4cb', 2, 15, 2, 0, 8.8),
    ('7e3905dc', 2, 15, 0, 0, 5.7),
    ('905b27fe', 2, 15, 1, 0, 6.9),
    ('3af5c198', 2, 15, 0, 1, 7.8)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

UPDATE jogadores SET ativo = FALSE WHERE id = '7e3905dc';

INSERT INTO jogadores (id, nome, overall, posicao, ativo, Tnome) VALUES
    ('b27d4911', 'Samuel Duarte', 89, 'PD', TRUE, 'Fúria Monlevade FC');

UPDATE jogadores SET overall = 92 WHERE id = '8f4a16ed';

INSERT INTO weekend_league (num_semana, Tnome) VALUES (3, 'Fúria Monlevade FC');

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (3, 1, 'Raposa_Azul', 4, 2, 54, 10, 5, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 3, 1, 0, 0, 6.5),
    ('c3e85a21', 3, 1, 0, 1, 6.4),
    ('d4f96b32', 3, 1, 0, 0, 7.5),
    ('e5a07c43', 3, 1, 0, 0, 7.6),
    ('f6b18d54', 3, 1, 0, 0, 7.3),
    ('18d3af76', 3, 1, 0, 0, 7.6),
    ('29e4b087', 3, 1, 0, 0, 6.3),
    ('4b06d2a9', 3, 1, 1, 0, 6.1),
    ('6d28f4cb', 3, 1, 1, 1, 8.6),
    ('b27d4911', 3, 1, 0, 1, 7.8),
    ('8f4a16ed', 3, 1, 1, 0, 7.9),
    ('905b27fe', 3, 1, 1, 1, 8.0)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (3, 2, 'Kenji_Ultra', 3, 0, 53, 9, 5, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 3, 2, 0, 0, 7.9),
    ('c3e85a21', 3, 2, 1, 0, 8.1),
    ('d4f96b32', 3, 2, 0, 0, 7.7),
    ('e5a07c43', 3, 2, 1, 0, 8.6),
    ('f6b18d54', 3, 2, 0, 0, 8.0),
    ('18d3af76', 3, 2, 0, 0, 7.6),
    ('29e4b087', 3, 2, 0, 0, 7.2),
    ('4b06d2a9', 3, 2, 0, 2, 6.8),
    ('6d28f4cb', 3, 2, 0, 0, 6.4),
    ('b27d4911', 3, 2, 1, 1, 9.4),
    ('905b27fe', 3, 2, 0, 0, 7.1),
    ('8f4a16ed', 3, 2, 0, 0, 6.9),
    ('5c17e3ba', 3, 2, 0, 0, 7.5)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (3, 3, 'DibreiTeu', 3, 2, 62, 10, 6, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 3, 3, 0, 0, 7.1),
    ('c3e85a21', 3, 3, 0, 0, 7.3),
    ('d4f96b32', 3, 3, 0, 0, 7.2),
    ('e5a07c43', 3, 3, 0, 0, 6.9),
    ('f6b18d54', 3, 3, 0, 0, 6.1),
    ('18d3af76', 3, 3, 0, 0, 6.8),
    ('29e4b087', 3, 3, 0, 0, 7.4),
    ('4b06d2a9', 3, 3, 2, 0, 8.4),
    ('6d28f4cb', 3, 3, 0, 0, 6.6),
    ('b27d4911', 3, 3, 0, 0, 7.7),
    ('8f4a16ed', 3, 3, 0, 0, 6.6),
    ('07c29e65', 3, 3, 0, 0, 7.5),
    ('a16c380f', 3, 3, 1, 0, 7.7),
    ('3af5c198', 3, 3, 0, 0, 6.7)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (3, 4, 'CapitãoÁguia', 2, 1, 40, 9, 3, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 3, 4, 0, 0, 7.5),
    ('c3e85a21', 3, 4, 0, 0, 6.6),
    ('d4f96b32', 3, 4, 0, 0, 6.9),
    ('e5a07c43', 3, 4, 0, 0, 6.8),
    ('f6b18d54', 3, 4, 0, 0, 7.4),
    ('18d3af76', 3, 4, 0, 0, 7.0),
    ('29e4b087', 3, 4, 0, 0, 7.8),
    ('4b06d2a9', 3, 4, 0, 1, 7.7),
    ('6d28f4cb', 3, 4, 2, 0, 8.6),
    ('b27d4911', 3, 4, 0, 0, 7.1),
    ('8f4a16ed', 3, 4, 0, 0, 7.0),
    ('a16c380f', 3, 4, 0, 0, 7.2)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (3, 5, 'Chuteira_Rosa', 3, 2, 60, 13, 8, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 3, 5, 0, 0, 7.1),
    ('c3e85a21', 3, 5, 0, 0, 7.0),
    ('d4f96b32', 3, 5, 0, 0, 7.4),
    ('e5a07c43', 3, 5, 0, 0, 7.1),
    ('f6b18d54', 3, 5, 0, 0, 7.6),
    ('18d3af76', 3, 5, 0, 0, 6.4),
    ('29e4b087', 3, 5, 0, 0, 6.8),
    ('4b06d2a9', 3, 5, 0, 0, 6.9),
    ('6d28f4cb', 3, 5, 0, 0, 8.4),
    ('a16c380f', 3, 5, 1, 0, 7.7),
    ('8f4a16ed', 3, 5, 1, 0, 7.8),
    ('b27d4911', 3, 5, 1, 0, 7.7)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (3, 6, 'Bielzin_7', 4, 1, 56, 13, 6, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 3, 6, 0, 0, 7.4),
    ('c3e85a21', 3, 6, 0, 1, 7.7),
    ('d4f96b32', 3, 6, 1, 0, 8.3),
    ('e5a07c43', 3, 6, 0, 0, 6.6),
    ('f6b18d54', 3, 6, 0, 0, 6.7),
    ('18d3af76', 3, 6, 0, 0, 7.2),
    ('29e4b087', 3, 6, 0, 0, 6.9),
    ('4b06d2a9', 3, 6, 0, 0, 7.3),
    ('6d28f4cb', 3, 6, 0, 0, 6.8),
    ('b27d4911', 3, 6, 1, 0, 7.6),
    ('905b27fe', 3, 6, 0, 1, 7.2),
    ('5c17e3ba', 3, 6, 2, 0, 8.6)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (3, 7, 'OldSchool_R9', 1, 2, 45, 12, 6, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 3, 7, 0, 0, 5.7),
    ('c3e85a21', 3, 7, 0, 0, 6.6),
    ('d4f96b32', 3, 7, 0, 0, 5.1),
    ('e5a07c43', 3, 7, 0, 0, 6.1),
    ('f6b18d54', 3, 7, 0, 0, 7.4),
    ('18d3af76', 3, 7, 0, 0, 6.0),
    ('29e4b087', 3, 7, 0, 0, 5.4),
    ('4b06d2a9', 3, 7, 1, 0, 5.7),
    ('6d28f4cb', 3, 7, 0, 0, 6.3),
    ('b27d4911', 3, 7, 0, 0, 7.0),
    ('8f4a16ed', 3, 7, 0, 1, 6.6),
    ('a16c380f', 3, 7, 0, 0, 6.0),
    ('5c17e3ba', 3, 7, 0, 0, 6.5)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (3, 8, 'PivôMaster', 3, 2, 56, 11, 7, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 3, 8, 0, 0, 7.0),
    ('c3e85a21', 3, 8, 1, 0, 7.2),
    ('d4f96b32', 3, 8, 0, 1, 7.0),
    ('e5a07c43', 3, 8, 0, 0, 7.7),
    ('f6b18d54', 3, 8, 0, 0, 7.7),
    ('18d3af76', 3, 8, 0, 0, 7.0),
    ('29e4b087', 3, 8, 0, 0, 6.9),
    ('4b06d2a9', 3, 8, 0, 1, 7.0),
    ('6d28f4cb', 3, 8, 1, 0, 7.7),
    ('b27d4911', 3, 8, 0, 0, 7.2),
    ('8f4a16ed', 3, 8, 1, 0, 7.4),
    ('3af5c198', 3, 8, 0, 0, 6.6),
    ('07c29e65', 3, 8, 0, 0, 7.2)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (3, 9, 'Fenomeno_JM', 2, 1, 51, 8, 6, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 3, 9, 0, 0, 8.6),
    ('c3e85a21', 3, 9, 0, 0, 7.5),
    ('d4f96b32', 3, 9, 0, 0, 7.2),
    ('e5a07c43', 3, 9, 0, 0, 6.5),
    ('f6b18d54', 3, 9, 0, 0, 6.9),
    ('18d3af76', 3, 9, 0, 0, 7.5),
    ('29e4b087', 3, 9, 0, 0, 6.9),
    ('4b06d2a9', 3, 9, 1, 0, 7.4),
    ('6d28f4cb', 3, 9, 0, 0, 6.4),
    ('b27d4911', 3, 9, 0, 0, 6.7),
    ('8f4a16ed', 3, 9, 1, 0, 8.5),
    ('3af5c198', 3, 9, 0, 0, 6.9)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (3, 10, 'Zagueiro_Raiz', 4, 3, 53, 17, 9, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 3, 10, 0, 0, 6.3),
    ('c3e85a21', 3, 10, 0, 0, 6.8),
    ('d4f96b32', 3, 10, 0, 1, 5.7),
    ('e5a07c43', 3, 10, 0, 0, 5.9),
    ('f6b18d54', 3, 10, 0, 0, 6.9),
    ('18d3af76', 3, 10, 0, 0, 6.6),
    ('29e4b087', 3, 10, 0, 0, 7.0),
    ('5c17e3ba', 3, 10, 0, 0, 7.7),
    ('6d28f4cb', 3, 10, 0, 0, 6.9),
    ('a16c380f', 3, 10, 0, 0, 6.9),
    ('8f4a16ed', 3, 10, 2, 0, 9.2),
    ('4b06d2a9', 3, 10, 0, 0, 7.3),
    ('905b27fe', 3, 10, 0, 1, 7.9),
    ('b27d4911', 3, 10, 2, 0, 8.9)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (3, 11, 'xX_Kaiser_Xx', 3, 2, 57, 10, 7, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('b27d4e10', 3, 11, 0, 0, 7.3),
    ('c3e85a21', 3, 11, 0, 0, 8.0),
    ('d4f96b32', 3, 11, 0, 0, 7.3),
    ('e5a07c43', 3, 11, 0, 0, 6.8),
    ('f6b18d54', 3, 11, 0, 0, 7.6),
    ('18d3af76', 3, 11, 1, 0, 8.6),
    ('29e4b087', 3, 11, 0, 0, 7.0),
    ('5c17e3ba', 3, 11, 0, 0, 6.9),
    ('6d28f4cb', 3, 11, 1, 0, 7.8),
    ('b27d4911', 3, 11, 0, 1, 7.0),
    ('8f4a16ed', 3, 11, 1, 1, 8.5),
    ('905b27fe', 3, 11, 0, 0, 6.4)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (3, 12, 'PedrinhoFC', 3, 3, 64, 11, 4, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 3, 12, 0, 0, 6.0),
    ('c3e85a21', 3, 12, 0, 0, 5.9),
    ('d4f96b32', 3, 12, 0, 1, 7.3),
    ('e5a07c43', 3, 12, 0, 0, 5.4),
    ('f6b18d54', 3, 12, 0, 0, 5.4),
    ('18d3af76', 3, 12, 0, 0, 7.3),
    ('29e4b087', 3, 12, 0, 0, 6.2),
    ('5c17e3ba', 3, 12, 1, 1, 6.8),
    ('6d28f4cb', 3, 12, 1, 0, 6.6),
    ('b27d4911', 3, 12, 1, 0, 6.8),
    ('8f4a16ed', 3, 12, 0, 0, 6.8),
    ('a16c380f', 3, 12, 0, 0, 5.9),
    ('905b27fe', 3, 12, 0, 0, 6.0),
    ('07c29e65', 3, 12, 0, 0, 4.8)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (3, 13, 'TheWall99', 4, 3, 65, 14, 7, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 3, 13, 0, 0, 7.3),
    ('c3e85a21', 3, 13, 0, 0, 7.3),
    ('d4f96b32', 3, 13, 1, 0, 8.1),
    ('e5a07c43', 3, 13, 0, 0, 7.6),
    ('f6b18d54', 3, 13, 0, 0, 7.4),
    ('18d3af76', 3, 13, 0, 0, 7.5),
    ('29e4b087', 3, 13, 0, 0, 6.7),
    ('4b06d2a9', 3, 13, 0, 2, 7.0),
    ('6d28f4cb', 3, 13, 1, 0, 8.3),
    ('b27d4911', 3, 13, 0, 0, 7.1),
    ('8f4a16ed', 3, 13, 1, 0, 7.9),
    ('07c29e65', 3, 13, 0, 0, 7.2),
    ('a16c380f', 3, 13, 1, 1, 8.2)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (3, 14, 'Mineiro_Gamer', 3, 1, 52, 10, 6, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 3, 14, 0, 0, 6.7),
    ('c3e85a21', 3, 14, 0, 0, 7.2),
    ('d4f96b32', 3, 14, 1, 1, 8.3),
    ('f6b18d54', 3, 14, 0, 0, 8.0),
    ('07c29e65', 3, 14, 0, 0, 7.3),
    ('18d3af76', 3, 14, 0, 0, 7.2),
    ('29e4b087', 3, 14, 0, 0, 6.8),
    ('4b06d2a9', 3, 14, 0, 0, 7.7),
    ('6d28f4cb', 3, 14, 0, 0, 6.9),
    ('b27d4911', 3, 14, 0, 1, 7.5),
    ('8f4a16ed', 3, 14, 2, 0, 8.4),
    ('5c17e3ba', 3, 14, 0, 1, 7.9),
    ('e5a07c43', 3, 14, 0, 0, 6.3),
    ('a16c380f', 3, 14, 0, 0, 6.8)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (3, 15, 'LoboGuará10', 3, 2, 39, 13, 5, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 3, 15, 0, 0, 5.8),
    ('c3e85a21', 3, 15, 0, 0, 6.4),
    ('d4f96b32', 3, 15, 0, 0, 7.0),
    ('e5a07c43', 3, 15, 0, 0, 7.4),
    ('f6b18d54', 3, 15, 0, 0, 7.1),
    ('18d3af76', 3, 15, 0, 0, 8.4),
    ('29e4b087', 3, 15, 0, 0, 7.9),
    ('4b06d2a9', 3, 15, 1, 0, 7.7),
    ('6d28f4cb', 3, 15, 0, 1, 6.7),
    ('a16c380f', 3, 15, 1, 1, 8.5),
    ('8f4a16ed', 3, 15, 0, 0, 7.6),
    ('905b27fe', 3, 15, 1, 0, 7.7)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO weekend_league (num_semana, Tnome) VALUES (4, 'Fúria Monlevade FC');

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (4, 1, 'Zé_da_Pelada', 4, 2, 53, 14, 8, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 4, 1, 0, 0, 7.2),
    ('c3e85a21', 4, 1, 1, 0, 8.8),
    ('d4f96b32', 4, 1, 0, 0, 7.9),
    ('e5a07c43', 4, 1, 0, 0, 5.6),
    ('f6b18d54', 4, 1, 0, 1, 7.4),
    ('18d3af76', 4, 1, 1, 0, 7.3),
    ('29e4b087', 4, 1, 0, 0, 6.6),
    ('4b06d2a9', 4, 1, 2, 1, 9.8),
    ('6d28f4cb', 4, 1, 0, 0, 5.5),
    ('b27d4911', 4, 1, 0, 0, 7.8),
    ('905b27fe', 4, 1, 0, 0, 7.1),
    ('3af5c198', 4, 1, 0, 1, 8.5),
    ('07c29e65', 4, 1, 0, 0, 7.1),
    ('a16c380f', 4, 1, 0, 0, 6.8)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (4, 2, 'Rush_BH', 6, 1, 53, 15, 10, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 4, 2, 0, 0, 8.2),
    ('c3e85a21', 4, 2, 0, 1, 8.0),
    ('d4f96b32', 4, 2, 1, 0, 7.4),
    ('e5a07c43', 4, 2, 0, 0, 8.0),
    ('f6b18d54', 4, 2, 0, 0, 7.6),
    ('18d3af76', 4, 2, 0, 0, 6.2),
    ('29e4b087', 4, 2, 2, 0, 7.3),
    ('4b06d2a9', 4, 2, 0, 2, 7.8),
    ('6d28f4cb', 4, 2, 0, 0, 7.3),
    ('b27d4911', 4, 2, 0, 1, 8.1),
    ('8f4a16ed', 4, 2, 3, 0, 9.6),
    ('07c29e65', 4, 2, 0, 0, 8.1),
    ('5c17e3ba', 4, 2, 0, 1, 8.5)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (4, 3, 'NoLookPass', 1, 2, 49, 9, 5, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('b27d4e10', 4, 3, 0, 0, 5.9),
    ('c3e85a21', 4, 3, 0, 0, 6.9),
    ('d4f96b32', 4, 3, 0, 0, 5.8),
    ('f6b18d54', 4, 3, 0, 0, 6.2),
    ('07c29e65', 4, 3, 0, 0, 5.7),
    ('18d3af76', 4, 3, 0, 0, 6.5),
    ('29e4b087', 4, 3, 0, 0, 5.8),
    ('4b06d2a9', 4, 3, 0, 0, 5.8),
    ('6d28f4cb', 4, 3, 0, 0, 6.2),
    ('b27d4911', 4, 3, 0, 0, 6.1),
    ('8f4a16ed', 4, 3, 0, 1, 6.3),
    ('905b27fe', 4, 3, 1, 0, 6.2),
    ('5c17e3ba', 4, 3, 0, 0, 5.2)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (4, 4, 'Tricolor_1902', 0, 2, 66, 10, 2, 'derrota');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 4, 4, 0, 0, 5.0),
    ('c3e85a21', 4, 4, 0, 0, 6.6),
    ('d4f96b32', 4, 4, 0, 0, 5.9),
    ('f6b18d54', 4, 4, 0, 0, 6.4),
    ('07c29e65', 4, 4, 0, 0, 6.4),
    ('18d3af76', 4, 4, 0, 0, 6.2),
    ('29e4b087', 4, 4, 0, 0, 5.0),
    ('4b06d2a9', 4, 4, 0, 0, 6.7),
    ('6d28f4cb', 4, 4, 0, 0, 6.3),
    ('b27d4911', 4, 4, 0, 0, 5.9),
    ('8f4a16ed', 4, 4, 0, 0, 5.3),
    ('e5a07c43', 4, 4, 0, 0, 6.3),
    ('905b27fe', 4, 4, 0, 0, 6.6),
    ('5c17e3ba', 4, 4, 0, 0, 6.1)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (4, 5, 'Galo_Doido', 4, 0, 47, 14, 9, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('a1f03c9e', 4, 5, 0, 0, 7.8),
    ('c3e85a21', 4, 5, 0, 0, 7.9),
    ('d4f96b32', 4, 5, 0, 1, 7.6),
    ('e5a07c43', 4, 5, 0, 0, 7.7),
    ('f6b18d54', 4, 5, 0, 0, 7.1),
    ('18d3af76', 4, 5, 0, 0, 7.3),
    ('29e4b087', 4, 5, 1, 0, 8.4),
    ('4b06d2a9', 4, 5, 1, 0, 8.1),
    ('6d28f4cb', 4, 5, 0, 1, 6.9),
    ('b27d4911', 4, 5, 0, 0, 6.3),
    ('905b27fe', 4, 5, 1, 0, 7.8),
    ('8f4a16ed', 4, 5, 1, 1, 7.4),
    ('07c29e65', 4, 5, 0, 0, 7.9)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;

INSERT INTO jogos (num_semana, numero_jogo, adversario, gols_feitos, gols_sofridos,
                   posse, finalizacoes, finalizacoes_no_alvo, resultado)
VALUES (4, 6, 'Raposa_Azul', 4, 0, 61, 13, 7, 'vitoria');
INSERT INTO estat_jogadores (Jid, num_semana, numero_jogo, gols, assistencias, nota) VALUES
    ('b27d4e10', 4, 6, 0, 0, 7.9),
    ('c3e85a21', 4, 6, 0, 0, 7.5),
    ('d4f96b32', 4, 6, 0, 0, 8.5),
    ('e5a07c43', 4, 6, 0, 0, 7.9),
    ('f6b18d54', 4, 6, 0, 0, 8.5),
    ('18d3af76', 4, 6, 0, 0, 8.3),
    ('29e4b087', 4, 6, 0, 0, 8.6),
    ('4b06d2a9', 4, 6, 2, 0, 9.6),
    ('6d28f4cb', 4, 6, 0, 0, 7.3),
    ('b27d4911', 4, 6, 2, 0, 8.5),
    ('905b27fe', 4, 6, 0, 1, 7.1),
    ('3af5c198', 4, 6, 0, 0, 7.2),
    ('5c17e3ba', 4, 6, 0, 0, 6.7)
AS novo ON DUPLICATE KEY UPDATE
    gols = novo.gols, assistencias = novo.assistencias, nota = novo.nota;
