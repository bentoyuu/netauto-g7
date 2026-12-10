"""Consulta de interfaces del CSR1000v con RESTCONF (basado en el lab 8.3.7)."""
import json

import requests
import urllib3

import config

urllib3.disable_warnings()  # el CSR1kv usa certificado autofirmado
HEADERS = {"Accept": "application/yang-data+json",
           "Content-Type": "application/yang-data+json"}


def url_base():
    return "https://" + config.obtener("ROUTER_IP", obligatorio=True) + "/restconf/data"


def credenciales():
    return (config.obtener("ROUTER_USER", obligatorio=True),
            config.obtener("ROUTER_PASS", obligatorio=True))


def get(ruta):
    resp = requests.get(url_base() + "/" + ruta, auth=credenciales(), headers=HEADERS,
                        verify=False, timeout=15)
    resp.raise_for_status()
    return resp.json()


def interfaces():
    """Lista de interfaces del modelo YANG ietf-interfaces."""
    return get("ietf-interfaces:interfaces")["ietf-interfaces:interfaces"]["interface"]


if __name__ == "__main__":
    for i in interfaces():
        ips = i.get("ietf-ip:ipv4", {}).get("address", [])
        ip = ips[0]["ip"] + "/" + ips[0]["netmask"] if ips else "sin IP"
        estado = "up" if i.get("enabled") else "down"
        print("{:<20}{:<8}{:<32}{}".format(i["name"], estado, ip, i.get("description", "")))
    print("\nJSON completo de la primera interfaz:")
    print(json.dumps(interfaces()[0], indent=2))
