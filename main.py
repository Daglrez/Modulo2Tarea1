import mysql.connector
import json
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from configuration.connection import DataBaseConnection


app = FastAPI()

@app.get("/")
async def read_root():
    return {"Hello": "World"}


@app.get("/usuarios")
async def get_usuarios():
    mydb = DataBaseConnection(host="localhost", user="root", password="123123123", database="mod2tarea1")
    mydb_connection = await mydb.get_connection()
    cursor = mydb_connection.cursor()
    cursor.execute("SELECT * FROM usuarios")
    data = cursor.fetchall()
    mydb_connection.close()
    return data

@app.get("/usuarios/{usuario_id}")
async def get_usuario(usuario_id: int):
    mydb = DataBaseConnection(host="localhost", user="root", password="123123123", database="mod2tarea1")
    mydb_connection = await mydb.get_connection()
    cursor = mydb_connection.cursor()
    cursor.execute(f"SELECT * FROM usuarios WHERE id = '{usuario_id}'")
    data = cursor.fetchone()
    mydb_connection.close()
    return data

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
    return JSONResponse(content={"message": "Usuario actualizado exitosamente"}, status_code=201)

@app.delete("/usuarios/{usuario_id}")
async def delete_usuario(usuario_id: int):
    mydb = DataBaseConnection(host="localhost", user="root", password="123123123", database="mod2tarea1")
    mydb_connection = await mydb.get_connection()
    cursor = mydb_connection.cursor()
    cursor.execute(f"DELETE FROM usuarios WHERE id = '{usuario_id}'")
    mydb_connection.commit()
    mydb_connection.close()
    return JSONResponse(content={"message": "Usuario eliminado exitosamente"}, status_code=200)