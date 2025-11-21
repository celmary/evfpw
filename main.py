from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def home():
    return render_template("index.html")


# EJERCICIO 1

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None

    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])

        precio_tarro = 9000
        total_sin_descuento = cantidad * precio_tarro

        # Descuentos
        if edad < 18:
            descuento = 0
        elif 18 <= edad <= 30:
            descuento = 0.15
        else:
            descuento = 0.25

        descuento_valor = total_sin_descuento * descuento
        total_con_descuento = total_sin_descuento - descuento_valor

        # Guardar valores numéricos sin formatear
        resultado = {
            "nombre": nombre,
            "total_sin_descuento": total_sin_descuento,
            "descuento_valor": descuento_valor,
            "total_con_descuento": total_con_descuento
        }

    return render_template("ejercicio1.html", resultado=resultado)




# EJERCICIO 2

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = None


    if request.method == 'POST':
        nombre = request.form['nombre']
        password = request.form['password']

        if nombre == "juan" and password == "admin":
            mensaje = f"Bienvenido administrador {nombre}"

        elif nombre == "pepe" and password == "user":
            mensaje = f"Bienvenido usuario {nombre}"

        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template("Ejercicio2.html", mensaje=mensaje)


if __name__ == '__main__':
    app.run(debug=True)



