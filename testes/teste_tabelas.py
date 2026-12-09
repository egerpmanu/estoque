from banco.conexao import conectar

TABELAS = [
    "produtos",
    "usuarios",
    "usuario_papeis",
    "solicitacoes",
    "solicitacao_itens",
    "solicitacao_historico"
]

with conectar() as conexao:
    with conexao.cursor() as cursor:
        cursor.execute("SELECT DATABASE()")
        print("Banco:", cursor.fetchone()[0])

        for tabela in TABELAS:
            cursor.execute("SELECT COUNT(*) FROM " + tabela)
            print(tabela, cursor.fetchone()[0])
