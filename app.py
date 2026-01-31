from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    mensaje = ""

    if request.method == "POST":
        nombre = request.form.get("nombre")
        mensaje = f"¡Hola, {nombre}! Bienvenido a tu primera web con Flask 🚀"

    return render_template("index.html", mensaje=mensaje)

if __name__ == "__main__":
    app.run(debug=True)
