"""Inventario desde el controlador SDN de Packet Tracer (basado en el lab 8.8.3).

Pasos: 1) pedir un ticket de servicio, 2) consultar /network-device y /host.
"""
import requests

import config

URL = config.obtener("SDN_URL", "http://localhost:58000/api/v1")


def obtener_ticket():
    """POST /ticket con usuario y clave -> devuelve el serviceTicket."""
    cuerpo = {"username": config.obtener("SDN_USER", obligatorio=True),
              "password": config.obtener("SDN_PASS", obligatorio=True)}
    resp = requests.post(URL + "/ticket", json=cuerpo, timeout=10)
    resp.raise_for_status()
    return resp.json()["response"]["serviceTicket"]


def listar(recurso, ticket):
    """GET /network-device o /host usando el ticket en la cabecera."""
    resp = requests.get(URL + "/" + recurso, headers={"X-Auth-Token": ticket}, timeout=10)
    resp.raise_for_status()
    return resp.json()["response"]


def inventario():
    """Devuelve los dispositivos de red en el formato comun del proyecto."""
    ticket = obtener_ticket()
    filas = []
    for d in listar("network-device", ticket):
        filas.append({"origen": "SDN Packet Tracer", "nombre": d.get("hostname"),
                      "ip": d.get("managementIpAddress"), "modelo": d.get("platformId"),
                      "tipo": d.get("type", ""), "estado": d.get("reachabilityStatus", "")})
    return filas


if __name__ == "__main__":
    tk = obtener_ticket()
    print("Ticket de servicio:", tk[:12] + "...")
    print("\n{:<10}{:<18}{:<18}{}".format("Equipo", "IP", "Plataforma", "Estado"))
    for d in listar("network-device", tk):
        print("{:<10}{:<18}{:<18}{}".format(
            d.get("hostname", ""), d.get("managementIpAddress", ""),
            d.get("platformId", ""), d.get("reachabilityStatus", "")))
    print("\n{:<8}{:<16}{}".format("Host", "IP", "MAC"))
    for h in listar("host", tk):
        print("{:<8}{:<16}{}".format(
            h.get("hostName", ""), h.get("hostIp", ""), h.get("hostMac", "")))
