"""Envio de mensajes a un espacio de Webex (basado en el lab 8.6.7)."""
import requests

import config

URL = "https://webexapis.com/v1"


def cabeceras():
    return {"Authorization": "Bearer " + config.obtener("WEBEX_TOKEN", obligatorio=True),
            "Content-Type": "application/json"}


def mi_usuario():
    return requests.get(URL + "/people/me", headers=cabeceras(), timeout=10).json()


def listar_salas():
    resp = requests.get(URL + "/rooms", headers=cabeceras(), params={"max": 20}, timeout=10)
    return resp.json().get("items", [])


def enviar(texto_markdown, sala=None):
    sala = sala or config.obtener("WEBEX_ROOM_ID", obligatorio=True)
    resp = requests.post(URL + "/messages", headers=cabeceras(),
                         json={"roomId": sala, "markdown": texto_markdown}, timeout=10)
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    print("Conectado como:", mi_usuario().get("displayName"))
    for s in listar_salas():
        print("Sala:", s["title"], "->", s["id"][:25] + "...")
    msg = enviar("**NetAuto G7**: prueba de notificacion desde Python")
    print("Mensaje enviado, id:", msg["id"][:25] + "...")
