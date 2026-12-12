import configparser
import os
import sys

import mysql.connector
from mysql.connector import errorcode


def pasta_base() -> str:
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


CAMINHO_CONFIG = os.path.join(pasta_base(), "config.ini")
PASTA_SQL = os.path.join(pasta_base(), "sql")


class ErroConexao(Exception):
    pass


def carregar_config() -> dict:
    if not os.path.exists(CAMINHO_CONFIG):
        raise ErroConexao(
            "Arquivo config.ini não encontrado.\n"
            "Copie o config.exemplo.ini, renomeie para config.ini "
            "e preencha os dados do seu MySQL."
        )

    parser = configparser.ConfigParser()
    parser.read(CAMINHO_CONFIG, encoding="utf-8")
    if "mysql" not in parser:
        raise ErroConexao("O config.ini precisa ter a seção [mysql].")

    secao = parser["mysql"]
    return {
        "host": secao.get("host", "localhost"),
        "port": secao.getint("port", 3306),
        "user": secao.get("user", "root"),
        "password": secao.get("password", ""),
        "database": secao.get("database", "futscoreboarder_academico"),
    }


def conectar(usar_banco: bool = True):
    config = carregar_config()
    if not usar_banco:
        config.pop("database")

    try:
        return mysql.connector.connect(use_pure=True, **config)
    except mysql.connector.Error as erro:
        if erro.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            raise ErroConexao(
                "Usuário ou senha do MySQL incorretos. Confira o config.ini."
            ) from erro
        if erro.errno == errorcode.ER_BAD_DB_ERROR:
            raise ErroConexao(
                f"O banco '{config.get('database')}' não existe no servidor."
            ) from erro
        raise ErroConexao(
            f"Não foi possível conectar ao MySQL em "
            f"{config['host']}:{config['port']}.\n"
            f"Verifique se o servidor MySQL está rodando.\n\nDetalhe: {erro.msg}"
        ) from erro


def banco_existe() -> bool:
    nome_banco = carregar_config()["database"]
    conn = conectar(usar_banco=False)
    try:
        cursor = conn.cursor()
        cursor.execute("SHOW DATABASES LIKE %s", (nome_banco,))
        return cursor.fetchone() is not None
    finally:
        conn.close()


def dividir_script(texto: str) -> list:
    delimitador = ";"
    comandos = []
    atual = []

    for linha in texto.splitlines():
        limpa = linha.strip()
        if limpa.upper().startswith("DELIMITER "):
            delimitador = limpa.split(None, 1)[1]
            continue
        if not limpa or limpa.startswith("--"):
            continue

        atual.append(linha)
        if limpa.endswith(delimitador):
            comando = "\n".join(atual).rstrip()[: -len(delimitador)].strip()
            if comando:
                comandos.append(comando)
            atual = []

    resto = "\n".join(atual).strip()
    if resto:
        comandos.append(resto)
    return comandos


def executar_script(nome_arquivo: str) -> int:
    caminho = os.path.join(PASTA_SQL, nome_arquivo)
    if not os.path.exists(caminho):
        raise ErroConexao(f"Script não encontrado: sql/{nome_arquivo}")

    with open(caminho, encoding="utf-8") as arquivo:
        comandos = dividir_script(arquivo.read())

    conn = conectar(usar_banco=False)
    try:
        cursor = conn.cursor()
        for comando in comandos:
            cursor.execute(comando)
            if cursor.with_rows:
                cursor.fetchall()
        conn.commit()
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        conn.close()
    return len(comandos)
