"""Pruebas automaticas (se ejecutan en Jenkins con pytest).

Se usan respuestas simuladas (mock) para no depender de equipos reales.
"""
import json
import os
import sys
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import config  # noqa: E402
import reporte  # noqa: E402
import restconf_config  # noqa: E402
import sdn_inventario  # noqa: E402

EQUIPOS = [
    {"origen": "SDN", "nombre": "R1", "ip": "192.168.101.1", "modelo": "ISR4331",
     "tipo": "Router", "estado": "Reachable"},
    {"origen": "Meraki", "nombre": "MR33", "ip": "-", "modelo": "MR33",
     "tipo": "wireless", "estado": "alerting"},
]


def respuesta(datos, codigo=200):
    r = mock.Mock(status_code=codigo)
    r.json.return_value = datos
    r.raise_for_status.return_value = None
    return r


def test_falta_variable_obligatoria(monkeypatch):
    monkeypatch.delenv("NO_EXISTE", raising=False)
    try:
        config.obtener("NO_EXISTE", obligatorio=True)
        assert False, "debio fallar"
    except SystemExit as e:
        assert "NO_EXISTE" in str(e)


def test_env_no_pisa_variables(tmp_path, monkeypatch):
    archivo = tmp_path / ".env"
    archivo.write_text("ROUTER_USER=otro\n# comentario\n")
    monkeypatch.setenv("ROUTER_USER", "cisco")
    config.cargar_env(str(archivo))
    assert os.environ["ROUTER_USER"] == "cisco"


def test_valor_de_plantilla_se_ignora(monkeypatch):
    monkeypatch.setenv("WEBEX_TOKEN", "escribir_aqui")
    assert config.obtener("WEBEX_TOKEN") is None


def test_resumen():
    assert reporte.resumen(EQUIPOS) == {"total": 2, "en_linea": 1, "con_alerta": 1}


def test_guardar_reportes(tmp_path):
    rutas = reporte.guardar(EQUIPOS, str(tmp_path))
    assert len(rutas) == 3 and all(os.path.exists(r) for r in rutas)
    datos = json.load(open(rutas[0], encoding="utf-8"))
    assert datos["resumen"]["total"] == 2
    assert "R1" in open(rutas[2], encoding="utf-8").read()


def test_texto_webex_indica_alertas():
    texto = reporte.texto_webex(EQUIPOS)
    assert "Con alerta: 1" in texto and "MR33" in texto


def test_sdn_inventario(monkeypatch):
    monkeypatch.setenv("SDN_USER", "cisco")
    monkeypatch.setenv("SDN_PASS", "x")
    ticket = respuesta({"response": {"serviceTicket": "TK-123"}})
    equipos = respuesta({"response": [{"hostname": "R1", "managementIpAddress": "10.0.0.1",
                                       "platformId": "ISR4300", "type": "Router",
                                       "reachabilityStatus": "Reachable"}]})
    with mock.patch("requests.post", return_value=ticket), \
            mock.patch("requests.get", return_value=equipos) as get:
        inv = sdn_inventario.inventario()
    assert inv[0]["nombre"] == "R1"
    assert get.call_args.kwargs["headers"]["X-Auth-Token"] == "TK-123"


def test_restconf_put_loopback(monkeypatch):
    monkeypatch.setenv("ROUTER_IP", "192.168.56.101")
    monkeypatch.setenv("ROUTER_USER", "cisco")
    monkeypatch.setenv("ROUTER_PASS", "x")
    with mock.patch("requests.put", return_value=respuesta({}, 201)) as put:
        assert restconf_config.crear_loopback() == 201
    assert put.call_args.args[0].endswith("interface=Loopback1")


def test_restconf_error(monkeypatch):
    monkeypatch.setenv("ROUTER_IP", "192.168.56.101")
    monkeypatch.setenv("ROUTER_USER", "cisco")
    monkeypatch.setenv("ROUTER_PASS", "x")
    malo = respuesta({}, 401)
    malo.text = "access-denied"
    with mock.patch("requests.put", return_value=malo):
        try:
            restconf_config.crear_loopback()
            assert False
        except SystemExit as e:
            assert "401" in str(e)
