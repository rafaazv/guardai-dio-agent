import hashlib
import hmac
import sqlite3


def gerar_hash_senha(senha: str, salt: bytes) -> bytes:
    """Gera hash seguro usando scrypt (recomendado para senhas)."""
    return hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=16384,
        r=8,
        p=1,
        dklen=64,
    )


def fazer_login(usuario: str, senha: str) -> str:
    """Verifica credenciais comparando o hash da senha em tempo constante."""
    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT password_hash, salt FROM usuarios WHERE username = ? LIMIT 1",
            (usuario,),
        )
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if not resultado:
        return "Acesso Negado."

    hash_salvo, salt = resultado
    hash_tentativa = gerar_hash_senha(senha, salt)

    if hmac.compare_digest(hash_salvo, hash_tentativa):
        return "Acesso Permitido!"
    return "Acesso Negado."