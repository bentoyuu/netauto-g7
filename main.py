"""Programa principal: arma el inventario, genera el reporte y avisa por Webex.

Uso:
    python3 main.py            -> usa todas las fuentes configuradas en .env
    python3 main.py sdn        -> solo el controlador de Packet Tracer
"""
import sys

import config
import reporte

FUENTES = {
    "sdn": ("SDN_PASS", "sdn_inventario"),
    "dnac": ("DNAC_PASS", "dnac_inventario"),
    "meraki": ("MERAKI_API_KEY", "meraki_inventario"),
}


def recolectar(elegidas):
    equipos = []
    for nombre in elegidas:
        variable, modulo = FUENTES[nombre]
        if not config.obtener(variable):
            print("[omitido] " + nombre + ": falta " + variable + " en .env")
            continue
        try:
            datos = __import__(modulo).inventario()
            print("[ok] {}: {} equipos".format(nombre, len(datos)))
            equipos += datos
        except Exception as error:  # una fuente caida no detiene el resto
            print("[error] {}: {}".format(nombre, error))
    return equipos


def main(argumentos):
    elegidas = [a for a in argumentos if a in FUENTES] or list(FUENTES)
    equipos = recolectar(elegidas)
    for ruta in reporte.guardar(equipos):
        print("Reporte creado:", ruta)
    if config.obtener("WEBEX_TOKEN") and config.obtener("WEBEX_ROOM_ID"):
        import webex_notificar
        try:
            webex_notificar.enviar(reporte.texto_webex(equipos))
            print("Resumen enviado a Webex")
        except Exception as error:
            print("[error] Webex:", error)
    else:
        print("[omitido] Webex: falta WEBEX_TOKEN / WEBEX_ROOM_ID en .env")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
