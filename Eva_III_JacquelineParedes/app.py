from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "POST":
        # Obtener datos del formulario
        nota1 = int(request.form["nota1"])
        nota2 = int(request.form["nota2"])
        nota3 = int(request.form["nota3"])
        asistencia = int(request.form["asistencia"])

        promedio = (int(nota1) + int(nota2) + int(nota3)) / int(3)
        estado = "Aprobado" if promedio >= 40 and asistencia >= 75 else "Reprobado"

        return render_template("ejercicio1.html",resultado=True,promedio=round(promedio, 2),estado=estado)
    return render_template("ejercicio1.html", resultado=False)

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    if request.method == "POST":
        nombre1 = request.form["nombre1"].strip()
        nombre2 = request.form["nombre2"].strip()
        nombre3 = request.form["nombre3"].strip()

        nombres = [nombre1, nombre2, nombre3]
        nombre_largo = max(nombres, key=len)
        longitud = len(nombre_largo)

        return render_template("ejercicio2.html",resultado=True,nombre_largo=nombre_largo,longitud=longitud)
    return render_template("ejercicio2.html", resultado=False)

if __name__ == "__main__":
    app.run(debug=True)