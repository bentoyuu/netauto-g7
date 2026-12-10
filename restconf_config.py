"""Cambio de configuracion con RESTCONF (basado en el lab 8.3.7).

Crea la interfaz Loopback1 (PUT, idempotente) y muestra las interfaces
antes y despues del cambio.
"""
import requests

import config
import restconf_consulta as rc

LOOPBACK = {
    "ietf-interfaces:interface": {
        "name": "Loopback1",
        "description": "NetAuto G7 - creada con RESTCONF",
        "type": "iana-if-type:softwareLoopback",
        "enabled": True,
        "ietf-ip:ipv4": {"address": [{"ip": "10.1.1.1", "netmask": "255.255.255.0"}]},
        "ietf-ip:ipv6": {},
    }
}


def nombres_interfaces():
    return [i["name"] for i in rc.interfaces()]


def crear_loopback(datos=LOOPBACK):
    nombre = datos["ietf-interfaces:interface"]["name"]
    url = rc.url_base() + "/ietf-interfaces:interfaces/interface=" + nombre
    resp = requests.put(url, json=datos, auth=rc.credenciales(), headers=rc.HEADERS,
                        verify=False, timeout=15)
    # 201 = creada, 204 = ya existia y se actualizo
    if resp.status_code not in (201, 204):
        raise SystemExit("Error " + str(resp.status_code) + ": " + resp.text)
    return resp.status_code


if __name__ == "__main__":
    print("Router:", config.obtener("ROUTER_IP"))
    print("ANTES  :", nombres_interfaces())
    codigo = crear_loopback()
    print("PUT Loopback1 -> HTTP", codigo, "(201 creada / 204 sin cambios)")
    print("DESPUES:", nombres_interfaces())
