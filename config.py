"""Configuracion del proyecto.

Las credenciales NO se escriben en el codigo: se leen del archivo .env
(que esta en .gitignore) o de variables de entorno (Jenkins / Docker).
"""
import os

RUTA_ENV = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")


def cargar_env(ruta=RUTA_ENV):
    """Lee un archivo .env con lineas CLAVE=valor y las pasa a os.environ."""
    if not os.path.exists(ruta):
        return
    with open(ruta, encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                clave, valor = linea.split("=", 1)
                os.environ.setdefault(clave.strip(), valor.strip())


def obtener(clave, defecto=None, obligatorio=False):
    """Devuelve una variable de configuracion; falla si es obligatoria y no existe."""
    valor = os.environ.get(clave, defecto)
    if valor == "escribir_aqui":  # valor de plantilla de .env.example
        valor = None
    if obligatorio and not valor:
        raise SystemExit("ERROR: falta la variable " + clave + " en el archivo .env")
    return valor


cargar_env()
