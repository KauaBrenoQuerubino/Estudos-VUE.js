from DataBase import initBD as db


TableName = "usuario"

def create(usuario):

    conn = db.get_connection()
    cursor = conn.cursor()

    sql = f"INSERT INTO {TableName} (nome, email, senha) VALUES (%s, %s, %s)"
    values = (usuario.nome, usuario.email, usuario.senha)

    cursor.execute(sql, values)

    conn.commit()

    return {"mensagem": "usuario inserido!"}

def update(usuario):
    conn = db.get_connection()
    cursor = conn.cursor()

    sql = f"UPDATE {TableName} SET nome = %s, email = %s, senha = %s where id = %s"
    values = (usuario.nome, usuario.email, usuario.senha, usuario.id)

    cursor.execute(sql, values)
    conn.commit()

    return {"mensagem": "usuario atualizado"}


def read(id):

    conn = db.get_connection()
    cursor = conn.cursor()

    sql = f"select * from {TableName} where id = %s"
    values = (id,)

    cursor.execute(sql, values)

    return cursor.fetchone()     


def readAll():
    conn = db.get_connection()
    cursor = conn.cursor()

    sql = f"select * from {TableName}"
    
    cursor.execute(sql)

    return cursor.fetchall()


def delete(id):
    conn = db.get_connection()
    cursor = conn.cursor()

    sql = f"delete from {TableName} where id = %s"
    values = (id,)

    cursor.execute(sql, values)
    conn.commit()

    return {"mensagem": "usuario deletado"}
