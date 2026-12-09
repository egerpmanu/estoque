def conectar():
    import mysql.connector
    from banco.config import CONFIG
    return mysql.connector.connect(**CONFIG)
