from flask import Flask, jsonify, request
from database import get_connection

app = Flask(__name__)

# CANCIONES

# LISTAR TODAS LAS CANCIONES
@app.route("/api/canciones", methods=["GET"])
def listar_canciones():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            c.id,
            c.titulo,
            a.nombre,
            c.album,
            c.genero,
            c.artista_id
        FROM canciones c
        INNER JOIN artistas a
        ON c.artista_id = a.id
        ORDER BY c.id
    """)

    datos = cursor.fetchall()

    canciones = []

    for fila in datos:

        canciones.append({

            "id": fila[0],
            "titulo": fila[1],
            "artista": fila[2],
            "album": fila[3],
            "genero": fila[4],
            "artista_id": fila[5]

        })

    cursor.close()
    conn.close()

    return jsonify(canciones)


# BUSCAR UNA CANCIÓN
@app.route("/api/canciones/<int:id>", methods=["GET"])
def obtener_cancion(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            c.id,
            c.titulo,
            a.nombre,
            c.album,
            c.genero,
            c.artista_id
        FROM canciones c
        INNER JOIN artistas a
        ON c.artista_id=a.id
        WHERE c.id=%s
    """,(id,))

    fila = cursor.fetchone()

    cursor.close()
    conn.close()

    if fila is None:

        return jsonify({
            "mensaje":"Canción no encontrada"
        }),404

    return jsonify({

        "id":fila[0],
        "titulo":fila[1],
        "artista":fila[2],
        "album":fila[3],
        "genero":fila[4],
        "artista_id":fila[5]

    })


# ARTISTAS
@app.route("/api/artistas", methods=["GET"])
def listar_artistas():

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("""
        SELECT *
        FROM artistas
        ORDER BY id
    """)

    datos=cursor.fetchall()

    artistas=[]

    for fila in datos:

        artistas.append({

            "id":fila[0],
            "nombre":fila[1],
            "pais":fila[2]

        })

    cursor.close()
    conn.close()

    return jsonify(artistas)


@app.route("/api/artistas/<int:id>", methods=["GET"])
def obtener_artista(id):

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("""
        SELECT *
        FROM artistas
        WHERE id=%s
    """,(id,))

    fila=cursor.fetchone()

    cursor.close()
    conn.close()

    if fila is None:

        return jsonify({
            "mensaje":"Artista no encontrado"
        }),404

    return jsonify({

        "id":fila[0],
        "nombre":fila[1],
        "pais":fila[2]

    })
# CREAR UNA CANCIÓN


@app.route("/api/canciones", methods=["POST"])
def crear_cancion():

    try:

        datos = request.get_json()

        titulo = datos["titulo"]
        album = datos["album"]
        genero = datos["genero"]
        artista_id = datos["artista_id"]

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO canciones
            (titulo, album, genero, artista_id)
            VALUES (%s,%s,%s,%s)
        """,
        (titulo, album, genero, artista_id))

        conn.commit()

        cursor.close()
        conn.close()

        return jsonify({
            "mensaje": "Canción agregada correctamente"
        }),201

    except Exception as e:

        return jsonify({
            "error": str(e)
        }),500


# CREAR ARTISTA


@app.route("/api/artistas", methods=["POST"])
def crear_artista():

    try:

        datos = request.get_json()

        nombre = datos["nombre"]
        pais = datos["pais"]

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO artistas
            (nombre,pais)
            VALUES(%s,%s)
        """,
        (nombre,pais))

        conn.commit()

        cursor.close()
        conn.close()

        return jsonify({
            "mensaje":"Artista agregado correctamente"
        }),201

    except Exception as e:

        return jsonify({
            "error":str(e)
        }),500
    
# ACTUALIZAR CANCIÓN


@app.route("/api/canciones/<int:id>", methods=["PUT"])
def actualizar_cancion(id):

    try:

        datos = request.get_json()

        titulo = datos["titulo"]
        album = datos["album"]
        genero = datos["genero"]
        artista_id = datos["artista_id"]

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE canciones
            SET
                titulo=%s,
                album=%s,
                genero=%s,
                artista_id=%s
            WHERE id=%s
        """,
        (titulo, album, genero, artista_id, id))

        conn.commit()

        if cursor.rowcount == 0:

            cursor.close()
            conn.close()

            return jsonify({
                "mensaje":"La canción no existe"
            }),404

        cursor.close()
        conn.close()

        return jsonify({
            "mensaje":"Canción actualizada correctamente"
        }),200

    except Exception as e:

        return jsonify({
            "error":str(e)
        }),500


# ACTUALIZAR ARTISTA


@app.route("/api/artistas/<int:id>", methods=["PUT"])
def actualizar_artista(id):

    try:

        datos = request.get_json()

        nombre = datos["nombre"]
        pais = datos["pais"]

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE artistas
            SET
                nombre=%s,
                pais=%s
            WHERE id=%s
        """,
        (nombre, pais, id))

        conn.commit()

        if cursor.rowcount == 0:

            cursor.close()
            conn.close()

            return jsonify({
                "mensaje":"El artista no existe"
            }),404

        cursor.close()
        conn.close()

        return jsonify({
            "mensaje":"Artista actualizado correctamente"
        }),200

    except Exception as e:

        return jsonify({
            "error":str(e)
        }),500
    
# ELIMINAR CANCIÓN

@app.route("/api/canciones/<int:id>", methods=["DELETE"])
def eliminar_cancion(id):

    try:

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM canciones
            WHERE id=%s
        """, (id,))

        conn.commit()

        if cursor.rowcount == 0:

            cursor.close()
            conn.close()

            return jsonify({
                "mensaje": "La canción no existe"
            }),404

        cursor.close()
        conn.close()

        return jsonify({
            "mensaje":"Canción eliminada correctamente"
        }),200

    except Exception as e:

        return jsonify({
            "error":str(e)
        }),500


# ELIMINAR ARTISTA

@app.route("/api/artistas/<int:id>", methods=["DELETE"])
def eliminar_artista(id):

    try:

        conn = get_connection()
        cursor = conn.cursor()

        # Verificar si el artista tiene canciones
        cursor.execute("""
            SELECT COUNT(*)
            FROM canciones
            WHERE artista_id=%s
        """,(id,))

        cantidad = cursor.fetchone()[0]

        if cantidad > 0:

            cursor.close()
            conn.close()

            return jsonify({

                "mensaje":"No se puede eliminar el artista porque tiene canciones asociadas."

            }),400

        cursor.execute("""
            DELETE FROM artistas
            WHERE id=%s
        """,(id,))

        conn.commit()

        if cursor.rowcount == 0:

            cursor.close()
            conn.close()

            return jsonify({

                "mensaje":"El artista no existe."

            }),404

        cursor.close()
        conn.close()

        return jsonify({

            "mensaje":"Artista eliminado correctamente."

        }),200

    except Exception as e:

        return jsonify({

            "error":str(e)

        }),500


# PÁGINA PRINCIPAL API

@app.route("/")
def inicio():

    return jsonify({

        "mensaje":"🎧 API Playlist Eryx",

        "endpoints":{

            "GET /api/canciones":"Listar canciones",
            "GET /api/canciones/<id>":"Buscar canción",
            "POST /api/canciones":"Crear canción",
            "PUT /api/canciones/<id>":"Actualizar canción",
            "DELETE /api/canciones/<id>":"Eliminar canción",

            "GET /api/artistas":"Listar artistas",
            "GET /api/artistas/<id>":"Buscar artista",
            "POST /api/artistas":"Crear artista",
            "PUT /api/artistas/<id>":"Actualizar artista",
            "DELETE /api/artistas/<id>":"Eliminar artista"

        }

    })


# EJECUTAR API

if __name__ == "__main__":
    app.run(debug=True)

#http://127.0.0.1:5000/api/canciones