"""Exemplo de autenticação corrigida (mitigação de SQL Injection - CWE-89).

Demonstra a substituição de concatenação direta de strings SQL por consultas
parametrizadas (prepared statements) e verificação segura de hash de senha.
"""

import hashlib
import hmac
import os
import sqlite3


def gerar_hash_senha(senha: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    """Gera hash seguro de senha utilizando PBKDF2-HMAC-SHA256."""
    if salt is None:
        salt = os.urandom(16)
    hash_derivado = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, 100_000)
    return salt, hash_derivado


def inicializar_banco(conexao: sqlite3.Connection) -> None:
    """Cria tabela de usuários de exemplo para laboratório local."""
    cursor = conexao.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            salt BLOB NOT NULL,
            password_hash BLOB NOT NULL
        )
        """
    )

    salt, password_hash = gerar_hash_senha("SenhaForteExemplo#2026")
    cursor.execute(
        """
        INSERT OR IGNORE INTO usuarios (username, salt, password_hash)
        VALUES (?, ?, ?)
        """,
        ("estudante_dio", salt, password_hash),
    )
    conexao.commit()


def autenticar_usuario(conexao: sqlite3.Connection, username: str, senha: str) -> bool:
    """Autentica usuário usando consulta SQL parametrizada (mitiga CWE-89)."""
    if not username or not senha:
        return False

    cursor = conexao.cursor()
    # Consulta parametrizada: os dados do usuário nunca alteram a estrutura do SQL
    cursor.execute(
        "SELECT salt, password_hash FROM usuarios WHERE username = ?",
        (username,),
    )
    registro = cursor.fetchone()
    if not registro:
        return False

    salt, hash_esperado = registro
    _, hash_fornecido = gerar_hash_senha(senha, salt)
    return hmac.compare_digest(hash_fornecido, hash_esperado)


if __name__ == "__main__":
    with sqlite3.connect(":memory:") as conn:
        inicializar_banco(conn)
        print("Login válido:", autenticar_usuario(conn, "estudante_dio", "SenhaForteExemplo#2026"))
        print("Tentativa inválida:", autenticar_usuario(conn, "estudante_dio", "senha_errada"))
        print("Tentativa com entrada maliciosa bloqueada:", autenticar_usuario(conn, "estudante_dio' OR '1'='1", "qualquer"))
