from flask import Flask, render_template, request

app = Flask(__name__)


PRECIO_TARRO = 9000


usuarios = {
    "juan": "admin",
    "pepe": "user"
}


@app.route('/')
def inicio():
    return render_template("index.html")



@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad_tarros = int(request.form['tarros'])

        # Total antes del descuento
        total_sin_descuento = cantidad_tarros * PRECIO_TARRO


        if edad < 18:
            porcentaje_descuento = 0
        elif 18 <= edad <= 30:
            porcentaje_descuento = 0.15
        else:
            porcentaje_descuento = 0.25

        descuento = int(total_sin_descuento * porcentaje_descuento)
        total_final = total_sin_descuento - descuento

        return render_template(
            "resultado1.html",
            nombre=nombre,
            total=total_sin_descuento,
            porcentaje_descuento=int(porcentaje_descuento * 100),
            descuento=descuento,
            total_final=total_final
        )

    return render_template("ejercicio1.html")



# -----------------------
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        usuario = request.form['username']
        clave = request.form['password']

        if usuario in usuarios and usuarios[usuario] == clave:


            if usuario == "juan":
                mensaje = f"Bienvenido administrador {usuario}"
            else:
                mensaje = f"Bienvenido usuario {usuario}"

        else:
            mensaje = "Usuario o contraseña incorrectos"

        return render_template("resultado2.html", mensaje=mensaje)

    return render_template("ejercicio2.html")



if __name__ == '__main__':
    app.run(debug=True)