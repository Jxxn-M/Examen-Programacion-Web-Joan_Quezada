from flask import Flask, render_template, request

app = Flask(__name__)

# Usuarios registrados para el Ejercicio 2
USUARIOS = {
    "juan": {"password": "admin", "rol": "Administrador"},
    "pepe": {"password": "user", "rol": "Usuario"},
}

PRECIO_TARRO = 9000


def calcular_compra(edad: int, cantidad: int) -> tuple[int, float, float]:
    """Calcula el total sin descuento, el monto de descuento y el total a pagar."""
    total_sin_descuento = cantidad * PRECIO_TARRO

    if 18 <= edad <= 30:
        porcentaje_descuento = 0.15
    elif edad > 30:
        porcentaje_descuento = 0.25
    else:
        porcentaje_descuento = 0.0

    descuento = total_sin_descuento * porcentaje_descuento
    total_pagar = total_sin_descuento - descuento
    return total_sin_descuento, descuento, total_pagar


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        try:
            edad = int(request.form.get("edad", 0))
            cantidad = int(request.form.get("cantidad", 0))

            if edad < 0 or cantidad < 0:
                error = "La edad y la cantidad deben ser valores positivos."
            else:
                total_sin_descuento, descuento, total_pagar = calcular_compra(
                    edad, cantidad
                )
                resultado = {
                    "nombre": nombre,
                    "edad": edad,
                    "cantidad": cantidad,
                    "total_sin_descuento": total_sin_descuento,
                    "descuento": descuento,
                    "total_pagar": total_pagar,
                }
        except ValueError:
            error = "Por favor, ingresa valores numéricos válidos para edad y cantidad."

    return render_template("ejercicio1.html", resultado=resultado, error=error)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None
    nombre = ""

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        password = request.form.get("password", "")

        usuario = USUARIOS.get(nombre)
        if usuario and usuario["password"] == password:
            mensaje = f"Bienvenido {usuario['rol']} {nombre}"
        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template("ejercicio2.html", mensaje=mensaje, nombre=nombre)


if __name__ == "__main__":
    app.run(debug=True)