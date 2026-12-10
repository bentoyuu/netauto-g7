"""Panel web del inventario (Flask), basado en la app de los labs 6.2.7 y 6.3.6."""
import json
import os

from flask import Flask, render_template

app = Flask(__name__)
ARCHIVO = os.environ.get("INVENTARIO", "/home/miapp/reportes/inventario.json")


@app.route("/")
def inicio():
    datos = {"fecha": "-", "resumen": {"total": 0, "en_linea": 0, "con_alerta": 0},
             "equipos": []}
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, encoding="utf-8") as f:
            datos = json.load(f)
    return render_template("index.html", **datos)


@app.route("/salud")
def salud():
    return {"estado": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050)  # nosec - dentro del contenedor
