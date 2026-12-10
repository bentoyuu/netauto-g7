"""Inventario y salud de red desde Cisco DNA Center (sandbox DevNet).

Mismo patron que el lab 8.8.3: token -> GET con cabecera X-Auth-Token.
"""
import requests
import urllib3

import config

urllib3.disable_warnings()  # el sandbox usa certificado de laboratorio
URL = config.obtener("DNAC_URL", "https://sandboxdnac.cisco.com")


def obtener_token():
    resp = requests.post(URL + "/dna/system/api/v1/auth/token",
                         auth=(config.obtener("DNAC_USER", obligatorio=True),
                               config.obtener("DNAC_PASS", obligatorio=True)),
                         verify=False, timeout=15)
    resp.raise_for_status()
    return resp.json()["Token"]


def inventario():
    token = obtener_token()
    resp = requests.get(URL + "/dna/intent/api/v1/network-device",
                        headers={"X-Auth-Token": token}, verify=False, timeout=15)
    resp.raise_for_status()
    filas = []
    for d in resp.json()["response"]:
        filas.append({"origen": "DNA Center", "nombre": d.get("hostname"),
                      "ip": d.get("managementIpAddress"), "modelo": d.get("platformId"),
                      "tipo": d.get("role", ""), "estado": d.get("reachabilityStatus", "")})
    return filas


if __name__ == "__main__":
    for d in inventario():
        print("{nombre:<28}{ip:<16}{modelo:<20}{estado}".format(**d))
