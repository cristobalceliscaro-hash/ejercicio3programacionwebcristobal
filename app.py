from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "cambio_por_una_clave_segura"  # necesario para flash

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        try:

            nota1 = float(request.form.get('nota1', 0))
            nota2 = float(request.form.get('nota2', 0))
            nota3 = float(request.form.get('nota3', 0))
            asistencia = float(request.form.get('asistencia', 0))


            for i, n in enumerate([nota1, nota2, nota3], start=1):
                if not (10 <= n <= 70):
                    flash(f"Nota {i} debe estar entre 10 y 70.", "error")
                    return redirect(url_for('ejercicio1'))
            if not (0 <= asistencia <= 100):
                flash("Asistencia debe estar entre 0 y 100.", "error")
                return redirect(url_for('ejercicio1'))

            promedio = (nota1 + nota2 + nota3) / 3
            estado = "APROBADO" if (promedio >= 40 and asistencia >= 75) else "REPROBADO"


            return render_template('ejercicio1.html',
                                   resultado=True,
                                   nota1=nota1, nota2=nota2, nota3=nota3,
                                   asistencia=asistencia,
                                   promedio=round(promedio, 2),
                                   estado=estado)
        except ValueError:
            flash("Ingrese valores numéricos válidos.", "error")
            return redirect(url_for('ejercicio1'))

    # GET
    return render_template('ejercicio1.html', resultado=False)


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        nombre1 = request.form.get('nombre1', '').strip()
        nombre2 = request.form.get('nombre2', '').strip()
        nombre3 = request.form.get('nombre3', '').strip()

        # validación: nombres no vacíos y diferentes
        if not (nombre1 and nombre2 and nombre3):
            flash("Debe ingresar los 3 nombres.", "error")
            return redirect(url_for('ejercicio2'))
        if len({nombre1.lower(), nombre2.lower(), nombre3.lower()}) < 3:
            flash("Los nombres deben ser diferentes entre sí.", "error")
            return redirect(url_for('ejercicio2'))

        # encontrar el nombre con más caracteres
        nombres = [(nombre1, len(nombre1)), (nombre2, len(nombre2)), (nombre3, len(nombre3))]
        nombres.sort(key=lambda x: x[1], reverse=True)
        mayor_nombre, longitud = nombres[0]

        return render_template('ejercicio2.html',
                               resultado=True,
                               mayor_nombre=mayor_nombre,
                               longitud=longitud,
                               nombres=nombres)
    return render_template('ejercicio2.html', resultado=False)

if __name__ == '__main__':
    app.run(debug=True)