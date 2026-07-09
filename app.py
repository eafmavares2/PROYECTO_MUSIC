#Importacionesss
#Importamos las herramientas q vayamos a usar

#FLASK - es la clase principal
#render_templace - sirve para mostrar el archivo HTL
#request - sirve pa recibir la info q escribe el usuario
#redirec - cambia de pag
from flask import Flask, render_template, request, redirect
from database import get_connection

#Crear la aplicacion web 
app = Flask(__name__)

# CANCIONES :)
#ruta para mostrar todas las canciones
@app.route("/")
#carga la pag principal
def index():
 #conectarse con la base 
    conn = get_connection()
 #cursor q sirve para ejecutar sql 
    cursor = conn.cursor()
 #JOIN/unir las dos tablas 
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
 
 #Guardar todo los datos de la consulta 
    canciones = cursor.fetchall()

 #obtener artistas/ esto llena el select de html de artistas
    cursor.execute("""
        SELECT id,nombre
        FROM artistas
        ORDER BY nombre
    """)

    artistas = cursor.fetchall()

    cursor.close()
    conn.close()

#Enviar datos al HTML
    return render_template(
        "index.html",
        canciones=canciones,
        artistas=artistas
    )
#Flask manda toda la info al HTML por eso en el html esta {%for cancion in canciones%}

#Ruta para guardar nuevas canciones
@app.route("/guardar", methods=["POST"])
def guardar():

 #Leer los contenidos del formulario html
    titulo = request.form["titulo"]
    album = request.form["album"]
    genero = request.form["genero"]
    artista_id = request.form["artista_id"]
 
 #abrir la coneccion con postgresql
    conn = get_connection()
    #ejecutar instrucciones sql
    cursor = conn.cursor()

 #ejecutar el insert
 #Values indica q valores se van a guardar 
 #%s marcadores de posicion
    cursor.execute("""
        INSERT INTO canciones
        (titulo,album,genero,artista_id)
        VALUES(%s,%s,%s,%s)
    """,(titulo,album,genero,artista_id))
 
 #guardar
    conn.commit()

 #cerrar recursos
    cursor.close()
    conn.close()
 
 #retornar al inicio
    return redirect("/")

#Ruta pa abrir la pg de edición
#INT:ID - recibir un numero entero
@app.route("/editar/<int:id>")
def editar(id):

 #se abre la conexion con postgresql
    conn = get_connection()
 #cursor pa ejecutar las consultas SQL
    cursor = conn.cursor()
 
 #select para buscar solamente esa cancion
 #Usamos Where por q solo queremmos traer una cancion
 # %s es un marcador de posicion q se reemplaza por el id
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
 
 #fetchone por q solo esperamos una cancion
    cancion = cursor.fetchone()

 #Buscar artistas, por q el formulario necesita llenar el *select*
    cursor.execute("""
        SELECT id,nombre
        FROM artistas
        ORDER BY nombre
    """)
 
 #usamos fetchall por q queremos todos los artistas
    artistas = cursor.fetchall()

 #cerramos el cursor y el conn
    cursor.close()
    conn.close()
 
 #enviamos todo al html
    return render_template(
        "editar.html",
        cancion=cancion,
        artistas=artistas
    )

# ruta pa actualizar 
@app.route("/actualizar/<int:id>", methods=["POST"])
def actualizar(id):
 
 #Leer formulario
 #lee lo q el usuario escribio
    titulo=request.form["titulo"]
    album=request.form["album"]
    genero=request.form["genero"]
    artista_id=request.form["artista_id"]

    conn=get_connection()
    cursor=conn.cursor()
 
 #consulta q mmodifica un registro existente
 #SET indica q las columnas cambiaran
 #WHERE pa cambiar la cancion q elejimos
    cursor.execute("""
        UPDATE canciones
        SET
        titulo=%s,
        album=%s,
        genero=%s,
        artista_id=%s
        WHERE id=%s
    """,(titulo,album,genero,artista_id,id))

 #confirma el cambio de los datos pa q se guarden
    conn.commit()

    cursor.close()
    conn.close()
 
 #Despues de actualizar vuelve al inicio
    return redirect("/")


#ruta pa eliminar
@app.route("/eliminar/<int:id>")
def eliminar(id):

    conn=get_connection()
    cursor=conn.cursor()

 #elimina unicamente la cancion elegida
 #Where por q si no se borra toda la tabla
    cursor.execute(
        "DELETE FROM canciones WHERE id=%s",
        (id,)
    )
 
 #pa guardar el cambio
    conn.commit()

    cursor.close()
    conn.close() 

 #pa regresar a la lista
    return redirect("/")
 
#-----------------------------------------------------------------------------------------------

# ARTISTAS :/
#ruta para mostrar todos los artistas
@app.route("/artistas")
#carga la pag principal
def artistas():
 
 #conectarse con la base 
    conn = get_connection()
  #cursor q sirve para ejecutar sql 
    cursor = conn.cursor()
 
 #Seleccionar todos los datos de la tabla
    cursor.execute("""
        SELECT *
        FROM artistas
        ORDER BY id
    """)
 
 #Guardar todo los datos de la consulta 
    artistas = cursor.fetchall()

    cursor.close()
    conn.close()

 #Enviar datos al HTML
    return render_template(
        "artistas.html",
        artistas=artistas
    )
 #Flask manda toda la info al HTML por eso en el html esta {%for artista in artistas%}


#Ruta para guardar nuevos artistas
@app.route("/guardar_artista", methods=["POST"])
def guardar_artista():
 
 #Leer los contenidos del formulario html
    nombre = request.form["nombre"]
    
    pais = request.form["pais"]
 
 #abrir la coneccion con postgresql
    conn = get_connection()
  #ejecutar instrucciones sql
    cursor = conn.cursor()
 
 
 #ejecutar el insert
 #Values indica q valores se van a guardar 
 #%s marcadores de posicion
    cursor.execute("""
        INSERT INTO artistas
        (nombre,pais)
        VALUES(%s,%s)
    """,(nombre,pais))

 #guardar
    conn.commit()
 
 #cerrar recursos
    cursor.close()
    conn.close()
 
 #retornar al inicio 
    return redirect("/artistas")


 #Ruta pa abrir la pg de edición
 #INT:ID - recibir un numero entero
@app.route("/editar_artista/<int:id>")
def editar_artista(id):
   
   #se abre la conexion con postgresql
    conn = get_connection()
   #cursor pa ejecutar las consultas SQL
    cursor = conn.cursor()

  #select para buscar solamente ese artista
 #Usamos Where por q solo queremos traer un artistaa
 # %s es un marcador de posicion q se reemplaza por el id
    cursor.execute("""
        SELECT *
        FROM artistas
        WHERE id=%s
    """,(id,))
 
 #fetchone por q solo esperamos un artista
    artista = cursor.fetchone()
 
 #cerramos el cursor y el conn
    cursor.close()
    conn.close()
 
 #retornar a la pag de inicio
    return render_template(
        "editar_artista.html",
        artista=artista
    )

#Ruta pa actualizar
@app.route("/actualizar_artista/<int:id>", methods=["POST"])
def actualizar_artista(id):
 
 #Leer formulario
 #lee lo q el usuario escribio
    nombre = request.form["nombre"]
    pais = request.form["pais"]
 
 #abir coneccion con postgresql
    conn = get_connection()
 #cursor pa ejecutar las consultas sql
    cursor = conn.cursor()
 
  #consulta q modifica un registro existente
 #SET indica q las columnas cambiaran
 #WHERE pa cambiar la cancion q elejimos
    cursor.execute("""
        UPDATE artistas
        SET
            nombre=%s,
            pais=%s
        WHERE id=%s
    """,(nombre,pais,id))
 
  #confirmar q los datos se guarden
    conn.commit()
 
 #cerrar recursos
    cursor.close()
    conn.close()

 #retornar a la pag principal
    return redirect("/artistas")

 # ruta pa eliminar ps oe
  #int:id - cuando haces click en eliminar la url cambia 
@app.route("/eliminar_artista/<int:id>")
def eliminar_artista(id):

 #abrir la coneccion
    conn = get_connection()
 #cursor pa ejecutar consultas sql
    cursor = conn.cursor()

    # Pa verificar si el artista tiene canciones
    #count pa ver q los registros cumplan la condicion
    cursor.execute("""
        SELECT COUNT(*)
        FROM canciones
        WHERE artista_id=%s
    """,(id,))

 #guardar el resultado
    cantidad = cursor.fetchone()[0]
 
 #validacion, si el artista tiene una o mas canciones
    if cantidad > 0:

     #cerrar recursos
        cursor.close()
        conn.close()
      
      #retornar memnsaje luego de eliminar artista
      #si tiene canciones no se puede eliminar
        return "<h2 style='font-family:Arial'>❌ No puedes eliminar este artista porque tiene canciones asociadas.<br><br><a href='/artistas'>Volver</a></h2>"
   
   #se elimina el artista si no tiene canciones 
   #where pa eliminar un solo artista ps oe 
    cursor.execute("""
        DELETE FROM artistas
        WHERE id=%s
    """,(id,))
   #confirmar cambios 
    conn.commit()

 #cerrar recursos
    cursor.close()
    conn.close()
 
 #retornar a la pag principal
    return redirect("/artistas")


if __name__ == "__main__":
    app.run(debug=True)