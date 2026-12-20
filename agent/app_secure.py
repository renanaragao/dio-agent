"""Login com verificação de senha segura (versão corrigida).

Diferenças em relação ao app.py original:
- senha guardada como hash PBKDF2-HMAC-SHA256 com salt aleatório por usuário
- consulta parametrizada (mantida) e busca só do hash, sem SELECT *
- mensagem genérica para usuário inexistente e senha errada
- verificação em tempo constante com hmac.compare_digest
- limite de tentativas por usuário na janela de 15 minutos
- conexão sempre fechada (try/finally via contextlib.closing)
- validação de tamanho/ tipo da entrada
"""

import base64
import hashlib
import hmac
import logging
import os
import sqlite3
import time
from contextlib import closing

logger = logging.getLogger(__name__)

ITERACOES_PBKDF2 = 600_000
TAMANHO_CHAVE = 32
TAMANHO_SAL = 16
MAX_COMPRIMENTO_USUARIO = 150
MAX_COMPRIMENTO_SENHA = 1024
TENTATIVAS_MAX = 5
JANELA_BLOQUEIO_SEGUNDOS = 15 * 60
MENSAGEM_GENERICA = "Acesso negado"


def _hash_pbkdf2(senha: str, salt: bytes, iteracoes: int = ITERACOES_PBKDF2) -> str:
    chave = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, iteracoes, dklen=TAMANHO_CHAVE
    )
    return "pbkdf2_sha256${}${}${}".format(
        iteracoes,
        base64.b64encode(salt).decode("ascii"),
        base64.b64encode(chave).decode("ascii"),
    )


def hash_senha(senha: str) -> str:
    """Cria o hash de armazenamento, com salt novo a cada chamada."""
    return _hash_pbkdf2(senha, os.urandom(TAMANHO_SAL))


def verificar_senha(senha: str, hash_armazenado: str) -> bool:
    """Compara a senha com o hash usando comparação em tempo constante."""
    try:
        algoritmo, iteracoes, salt_b64, chave_b64 = hash_armazenado.split("$")
        if algoritmo != "pbkdf2_sha256":
            return False
        salt = base64.b64decode(salt_b64)
        esperado = base64.b64decode(chave_b64)
        calculada = hashlib.pbkdf2_hmac(
            "sha256",
            senha.encode("utf-8"),
            salt,
            int(iteracoes),
            dklen=len(esperado),
        )
        return hmac.compare_digest(calculada, esperado)
    except (ValueError, TypeError):
        return False


# Hash fictício: faz o "usuário inexistente" gastar o mesmo tempo que um usuário real.
_HASH_USUARIO_INEXISTENTE = hash_senha(os.urandom(32).hex())


def _entrada_valida(usuario, senha) -> bool:
    return (
        isinstance(usuario, str)
        and isinstance(senha, str)
        and 0 < len(usuario) <= MAX_COMPRIMENTO_USUARIO
        and 0 < len(senha) <= MAX_COMPRIMENTO_SENHA
    )


def _bloqueado(conn, usuario: str) -> bool:
    limite = time.time() - JANELA_BLOQUEIO_SEGUNDOS
    falhas = conn.execute(
        "SELECT COUNT(*) FROM tentativas_login "
        "WHERE usuario = ? AND sucesso = 0 AND ts > ?",
        (usuario, limite),
    ).fetchone()[0]
    return falhas >= TENTATIVAS_MAX


def _registrar_tentativa(conn, usuario: str, sucesso: bool) -> None:
    conn.execute(
        "INSERT INTO tentativas_login (usuario, sucesso, ts) VALUES (?, ?, ?)",
        (usuario, 1 if sucesso else 0, time.time()),
    )
    # limpeza simples do histórico antigo
    conn.execute("DELETE FROM tentativas_login WHERE ts < ?", (time.time() - 86400,))


def criar_bd(caminho_db: str = "usuarios.db") -> None:
    """Cria o schema. Em produção, use migrações versionadas."""
    with closing(sqlite3.connect(caminho_db)) as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS usuarios ("
            " id INTEGER PRIMARY KEY,"
            " usuario TEXT NOT NULL UNIQUE,"
            " senha_hash TEXT NOT NULL,"
            " criado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)"
        )
        conn.execute(
            "CREATE TABLE IF NOT EXISTS tentativas_login ("
            " id INTEGER PRIMARY KEY,"
            " usuario TEXT NOT NULL,"
            " sucesso INTEGER NOT NULL,"
            " ts REAL NOT NULL)"
        )
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_tentativas_usuario_ts "
            "ON tentativas_login (usuario, ts)"
        )
        conn.commit()


def criar_usuario(usuario: str, senha: str, caminho_db: str = "usuarios.db") -> None:
    """Cadastro de demonstração. Em produção, este fluxo é de autenticação/registro
    com confirmação e política de senha — nunca aceite senha em query string."""
    if not _entrada_valida(usuario, senha):
        raise ValueError("Usuário ou senha inválidos")
    with closing(sqlite3.connect(caminho_db)) as conn:
        conn.execute(
            "INSERT INTO usuarios (usuario, senha_hash) VALUES (?, ?)",
            (usuario, hash_senha(senha)),
        )
        conn.commit()


def fazer_login(usuario, senha, caminho_db: str = "usuarios.db") -> str:
    """Verifica credenciais. Retorna mensagens genéricas, sem revelar se o
    usuário existe."""
    if not _entrada_valida(usuario, senha):
        return MENSAGEM_GENERICA

    try:
        # closing() garante o close() mesmo com exceção
        with closing(sqlite3.connect(caminho_db, timeout=5)) as conn:
            conn.execute("PRAGMA busy_timeout = 5000")

            if _bloqueado(conn, usuario):
                return MENSAGEM_GENERICA

            linha = conn.execute(
                "SELECT senha_hash FROM usuarios WHERE usuario = ?",
                (usuario,),
            ).fetchone()

            if linha is None:
                # gasta tempo similar e registra a tentativa
                verificar_senha(senha, _HASH_USUARIO_INEXISTENTE)
                _registrar_tentativa(conn, usuario, False)
                conn.commit()
                return MENSAGEM_GENERICA

            if verificar_senha(senha, linha[0]):
                conn.execute(
                    "DELETE FROM tentativas_login WHERE usuario = ? AND sucesso = 0",
                    (usuario,),
                )
                _registrar_tentativa(conn, usuario, True)
                conn.commit()
                return "Acesso concedido"

            _registrar_tentativa(conn, usuario, False)
            conn.commit()
            return MENSAGEM_GENERICA
    except sqlite3.Error:
        # não vazamento de detalhes para o chamador; detalhe só no log interno
        logger.warning("Falha ao autenticar", exc_info=True)
        return MENSAGEM_GENERICA
