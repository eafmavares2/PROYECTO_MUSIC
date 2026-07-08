from flask import Flask, render_template, request, redirect
from database import get_connection

app = Flask(__name__)

# CANCIONES :)

@app.route("/")
def index():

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

    canciones = cursor.fetchall()

    cursor.execute("""
        SELECT id,nombre
        FROM artistas
        ORDER BY nombre
    """)

    artistas = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "index.html",
        canciones=canciones,
        artistas=artistas
    )


@app.route("/guardar", methods=["POST"])
def guardar():

    titulo = request.form["titulo"]
    album = request.form["album"]
    genero = request.form["genero"]
    artista_id = request.form["artista_id"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO canciones
        (titulo,album,genero,artista_id)
        VALUES(%s,%s,%s,%s)
    """,(titulo,album,genero,artista_id))

    conn.commit()

    cursor.close()
    conn.close()

    return redirect("/")


@app.route("/editar/<int:id>")
def editar(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            titulo,
            album,
            genero,
            artista_id
        FROM canciones
        WHERE id=%s
    """,(id,))

    cancion = cursor.fetchone()

    cursor.execute("""
        SELECT id,nombre
        FROM artistas
        ORDER BY nombre
    """)

    artistas = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "editar.html",
        cancion=cancion,
        artistas=artistas
    )


@app.route("/actualizar/<int:id>", methods=["POST"])
def actualizar(id):

    titulo=request.form["titulo"]
    album=request.form["album"]
    genero=request.form["genero"]
    artista_id=request.form["artista_id"]

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("""
        UPDATE canciones
        SET
        titulo=%s,
        album=%s,
        genero=%s,
        artista_id=%s
        WHERE id=%s
    """,(titulo,album,genero,artista_id,id))

    conn.commit()

    cursor.close()
    conn.close()

    return redirect("/")


@app.route("/eliminar/<int:id>")
def eliminar(id):

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute(
        "DELETE FROM canciones WHERE id=%s",
        (id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return redirect("/")

# ARTISTAS :/

@app.route("/artistas")
def artistas():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM artistas
        ORDER BY id
    """)

    artistas = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "artistas.html",
        artistas=artistas
    )


@app.route("/guardar_artista", methods=["POST"])
def guardar_artista():

    nombre = request.form["nombre"]
    pais = request.form["pais"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO artistas
        (nombre,pais)
        VALUES(%s,%s)
    """,(nombre,pais))

    conn.commit()

    cursor.close()
    conn.close()

    return redirect("/artistas")


@app.route("/editar_artista/<int:id>")
def editar_artista(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM artistas
        WHERE id=%s
    """,(id,))

    artista = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template(
        "editar_artista.html",
        artista=artista
    )


@app.route("/actualizar_artista/<int:id>", methods=["POST"])
def actualizar_artista(id):

    nombre = request.form["nombre"]
    pais = request.form["pais"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE artistas
        SET
            nombre=%s,
            pais=%s
        WHERE id=%s
    """,(nombre,pais,id))

    conn.commit()

    cursor.close()
    conn.close()

    return redirect("/artistas")


@app.route("/eliminar_artista/<int:id>")
def eliminar_artista(id):

    conn = get_connection()
    cursor = conn.cursor()

    # Pa verificar si el artista tiene canciones
    cursor.execute("""
        SELECT COUNT(*)
        FROM canciones
        WHERE artista_id=%s
    """,(id,))

    cantidad = cursor.fetchone()[0]

    if cantidad > 0:

        cursor.close()
        conn.close()

        return "<h2 style='font-family:Arial'>❌ No puedes eliminar este artista porque tiene canciones asociadas.<br><br><a href='/artistas'>Volver</a></h2>"

    cursor.execute("""
        DELETE FROM artistas
        WHERE id=%s
    """,(id,))

    conn.commit()

    cursor.close()
    conn.close()

    return redirect("/artistas")


if __name__ == "__main__":
    app.run(debug=True)