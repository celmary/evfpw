from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")


# EJERCICIO 1

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    estado = None
    error = None

    if request.method == "POST":
        try:
            n1 = float(request.form["nota1"])
            n2 = float(request.form["nota2"])
            n3 = float(request.form["nota3"])
            asistencia = float(request.form["asistencia"])

            # Validaciones
            if not (10 <= n1 <= 70 and 10 <= n2 <= 70 and 10 <= n3 <= 70):
                error = "Las notas deben estar entre 10 y 70."
            elif not (0 <= asistencia <= 100):
                error = "La asistencia debe ser entre 0% y 100%."
            else:
                # Calcular promedio
                promedio = (n1 + n2 + n3) / 3
                resultado = round(promedio, 2)

                # Condiciones para aprobar
                if resultado >= 40 and asistencia >= 75:
                    estado = "APROBADO"
                else:
                    estado = "REPROBADO"

        except:
            error = "Error: ingrese valores numéricos válidos."

    return render_template("ejercicio1.html", resultado=resultado, estado=estado, error=error)


# EJERCICIO 2

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    nombre_largo = None
    cantidad = None
    error = None

    if request.method == "POST":
        n1 = request.form["nombre1"].strip()
        n2 = request.form["nombre2"].strip()
        n3 = request.form["nombre3"].strip()

        if not n1 or not n2 or not n3:
            error = "Debe ingresar los 3 nombres."
        elif len({n1, n2, n3}) < 3:
            error = "Los nombres deben ser diferentes."
        else:
            nombres = [n1, n2, n3]
            nombre_largo = max(nombres, key=len)
            cantidad = len(nombre_largo)

    return render_template(
        "ejercicio2.html",
        nombre_largo=nombre_largo,
        cantidad=cantidad,
        error=error
    )

# EJECUTAR FLASK

if __name__ == "__main__":
    app.run(debug=True)
