"""Inventario desde Meraki Dashboard API v1."""
import requests

import config

URL = "https://api.meraki.com/api/v1"


def cabeceras():
    return {"Authorization": "Bearer " + config.obtener("MERAKI_API_KEY", obligatorio=True)}


def inventario():
    filas = []
    orgs = requests.get(URL + "/organizations", headers=cabeceras(), timeout=15).json()
    for org in orgs[:1]:  # primera organizacion (la del sandbox)
        resp = requests.get(URL + "/organizations/" + org["id"] + "/devices/statuses",
                            headers=cabeceras(), timeout=15)
        for d in resp.json():
            filas.append({"origen": "Meraki", "nombre": d.get("name") or d.get("serial"),
                          "ip": d.get("lanIp") or d.get("publicIp") or "-",
                          "modelo": d.get("model"), "tipo": d.get("productType", ""),
                          "estado": d.get("status", "")})
    return filas


if __name__ == "__main__":
    for d in inventario():
        print("{nombre:<25}{modelo:<12}{ip:<16}{estado}".format(**d))
