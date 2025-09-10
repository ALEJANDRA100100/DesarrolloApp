# login.py
# Módulo de login básico hecho por un aprendiz :)

import sqlite3, hashlib

DB_NAME = "usuarios.db"

def crear_tabla():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS usuarios (correo TEXT PRIMARY KEY, contraseña TEXT)")
    conn.commit()
    conn.close()

def registrar_usuario(correo, contraseña):
    crear_tabla()
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    try:
        hash_pass = hashlib.sha256(contraseña.encode()).hexdigest()
        cursor.execute("INSERT INTO usuarios (correo, contraseña) VALUES (?, ?)", (correo, hash_pass))
        conn.commit()
        return True, "Usuario registrado con éxito"
    except sqlite3.IntegrityError:
        return False, "El correo ya existe"
    finally:
        conn.close()

def iniciar_sesion(correo, contraseña):
    crear_tabla()
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    hash_pass = hashlib.sha256(contraseña.encode()).hexdigest()
    cursor.execute("SELECT * FROM usuarios WHERE correo=? AND contraseña=?", (correo, hash_pass))
    fila = cursor.fetchone()
    conn.close()
    if fila:
        return True, "Inicio de sesión correcto"
    else:
        return False, "Correo o contraseña incorrectos"
