import mysql.connector

def conectar():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="EmpresaAna"
    )

    if conn.is_connected():
        print("Conexión a la base de datos realizada correctamente")
    
    return conn
conectar()