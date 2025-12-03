import os
import requests
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from configuration.connection import DataBaseConnection
from service.spotifywebapi import get_spotify_token


# Parte 1 - Configuración de la API con FastAPI
app = FastAPI()


# Ruta para leer todos los usuarios
@app.get("/usuarios")
async def get_usuarios():
    mydb = DataBaseConnection(host="localhost", user="root", password="123123123", database="mod2tarea1")
    mydb_connection = await mydb.get_connection()
    cursor = mydb_connection.cursor()
    cursor.execute("SELECT * FROM usuarios")
    data = cursor.fetchall()
    mydb_connection.close()
    return data

# Ruta para leer un usuario por ID
@app.get("/usuarios/{usuario_id}")
async def get_usuario(usuario_id: int):
    mydb = DataBaseConnection(host="localhost", user="root", password="123123123", database="mod2tarea1")
    mydb_connection = await mydb.get_connection()
    cursor = mydb_connection.cursor()
    cursor.execute(f"SELECT * FROM usuarios WHERE id = '{usuario_id}'")
    data = cursor.fetchone()
    mydb_connection.close()
    return data

# Ruta para crear un nuevo usuario
@app.post("/usuarios")
async def create_usuario(request: Request):
    usuario_data = await request.json()
    nombre = usuario_data.get("nombre")
    generos = usuario_data.get("generos")

    mydb = DataBaseConnection(host="localhost", user="root", password="123123123", database="mod2tarea1")
    mydb_connection = await mydb.get_connection()
    cursor = mydb_connection.cursor()
    cursor.execute(f"INSERT INTO usuarios (nombre, generos) VALUES ('{nombre}', '{generos}')")
    mydb_connection.commit()
    mydb_connection.close()
    return JSONResponse(content={"message": "Usuario creado exitosamente"}, status_code=201)

# Ruta para actualizar un usuario existente
@app.put("/usuarios/{usuario_id}")
async def update_usuario(usuario_id: int, request: Request):
    usuario_data = await request.json()
    nombre = usuario_data.get("nombre")
    generos = usuario_data.get("generos")

    mydb = DataBaseConnection(host="localhost", user="root", password="123123123", database="mod2tarea1")
    mydb_connection = await mydb.get_connection()
    cursor = mydb_connection.cursor()
    cursor.execute(f"UPDATE usuarios SET nombre = '{nombre}', generos = '{generos}' WHERE id = '{usuario_id}'")
    mydb_connection.commit()
    mydb_connection.close()
    return JSONResponse(content={"message": "Usuario actualizado exitosamente"}, status_code=200)

# Ruta para eliminar un usuario
@app.delete("/usuarios/{usuario_id}")
async def delete_usuario(usuario_id: int):
    mydb = DataBaseConnection(host="localhost", user="root", password="123123123", database="mod2tarea1")
    mydb_connection = await mydb.get_connection()
    cursor = mydb_connection.cursor()
    cursor.execute(f"DELETE FROM usuarios WHERE id = '{usuario_id}'")
    mydb_connection.commit()
    mydb_connection.close()
    return JSONResponse(content={"message": "Usuario eliminado exitosamente"}, status_code=200)

# Ruta para almacenar preferencias musicales
@app.post("/preferencias musicales")
async def store_preferencias_musicales(request: Request):
    preferencias_data = await request.json()
    usuario_id = preferencias_data.get("usuario_id")
    genero = preferencias_data.get("genero")

    mydb = DataBaseConnection(host="localhost", user="root", password="123123123", database="mod2tarea1")
    mydb_connection = await mydb.get_connection()
    cursor = mydb_connection.cursor()
    cursor.execute(f"INSERT INTO preferencias_musicales (usuario_id, genero) VALUES ('{usuario_id}', '{genero}')")
    mydb_connection.commit()
    mydb_connection.close()
    return JSONResponse(content={"message": "Preferencias musicales almacenadas exitosamente"}, status_code=201)


# PARTE 2 - Integración con la API de Spotify

# Obtener el token de acceso de Spotify

@app.get("/spotify/token")
def get_token():
    token_headers = get_spotify_token()
    return token_headers



