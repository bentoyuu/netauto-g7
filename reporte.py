"""Generacion automatica de reportes (JSON, CSV y HTML)."""
import csv
import json
import os
from datetime import datetime

CARPETA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reportes")
CAMPOS = ["origen", "nombre", "ip", "modelo", "tipo", "estado"]
EN_LINEA = ("reachable", "online", "up")


def resumen(equipos):
    total = len(equipos)
    ok = sum(1 for e in equipos if str(e.get("estado", "")).lower() in EN_LINEA)
    return {"total": total, "en_linea": ok, "con_alerta": total - ok}


def guardar(equipos, carpeta=CARPETA):
    """Guarda el inventario en JSON, CSV y HTML. Devuelve las rutas creadas."""
    os.makedirs(carpeta, exist_ok=True)
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M")
    datos = {"fecha": fecha, "resumen": resumen(equipos), "equipos": equipos}

    ruta_json = os.path.join(carpeta, "inventario.json")
    with open(ruta_json, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=2, ensure_ascii=False)

    ruta_csv = os.path.join(carpeta, "inventario.csv")
    with open(ruta_csv, "w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=CAMPOS, extrasaction="ignore")
        escritor.writeheader()
        escritor.writerows(equipos)

    filas = "".join(
        "<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>".format(
            *[e.get(c, "") for c in CAMPOS]) for e in equipos)
    r = datos["resumen"]
    html = ("<html><head><meta charset='utf-8'><title>Reporte de red</title></head><body>"
            "<h1>Reporte de red - NetAuto G7</h1><p>Generado: " + fecha + "</p>"
            "<p>Total: {total} | En linea: {en_linea} | Con alerta: {con_alerta}</p>".format(**r) +
            "<table border='1'><tr><th>Origen</th><th>Nombre</th><th>IP</th><th>Modelo</th>"
            "<th>Tipo</th><th>Estado</th></tr>" + filas + "</table></body></html>")
    ruta_html = os.path.join(carpeta, "inventario.html")
    with open(ruta_html, "w", encoding="utf-8") as f:
        f.write(html)
    return [ruta_json, ruta_csv, ruta_html]


def texto_webex(equipos):
    r = resumen(equipos)
    alertas = [e["nombre"] for e in equipos
               if str(e.get("estado", "")).lower() not in EN_LINEA]
    texto = ("**Reporte NetAuto G7** ({})\n- Equipos: {}\n- En linea: {}\n- Con alerta: {}"
             .format(datetime.now().strftime("%d/%m %H:%M"), r["total"], r["en_linea"],
                     r["con_alerta"]))
    if alertas:
        texto += "\n- Revisar: " + ", ".join(str(a) for a in alertas[:5])
    return texto
