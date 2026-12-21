"""Exemplo de consulta parametrizada com dados de teste em memória."""
import sqlite3
from contextlib import closing


def conta_ativa(conexao, nome):
    resultado = conexao.execute(
        "SELECT 1 FROM contas WHERE nome = ? AND ativa = 1",
        (nome,),
    )
    return resultado.fetchone() is not None


def validar():
    with closing(sqlite3.connect(":memory:")) as conexao:
        conexao.execute("CREATE TABLE contas (nome TEXT PRIMARY KEY, ativa INTEGER)")
        conexao.executemany(
            "INSERT INTO contas VALUES (?, ?)",
            [("ana", 1), ("bruno", 0)],
        )
        casos = [("ana", True), ("bruno", False), ("D'Ávila", False)]
        for nome, esperado in casos:
            resultado = conta_ativa(conexao, nome)
            if resultado != esperado:
                raise AssertionError(f"{nome!r}: esperado {esperado}, obtido {resultado}")
            print(f"{nome!r}: OK")


if __name__ == "__main__":
    validar()
