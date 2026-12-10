"""Consulta y cambio de configuracion con NETCONF (basado en el lab 8.3.6)."""
import xml.dom.minidom

from ncclient import manager

import config

CONFIG_BANNER = """
<config>
  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
    <banner>
      <motd>
        <banner>^C Acceso solo para personal autorizado - NetAuto G7 ^C</banner>
      </motd>
    </banner>
  </native>
</config>
"""

FILTRO_BANNER = """
<filter>
  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
    <banner/>
  </native>
</filter>
"""


def conectar():
    return manager.connect(host=config.obtener("ROUTER_IP", obligatorio=True), port=830,
                           username=config.obtener("ROUTER_USER", obligatorio=True),
                           password=config.obtener("ROUTER_PASS", obligatorio=True),
                           hostkey_verify=False)


def bonito(xml_texto):
    return xml.dom.minidom.parseString(xml_texto).toprettyxml(indent="  ")


if __name__ == "__main__":
    with conectar() as m:
        print("Capacidades YANG del router:", len(list(m.server_capabilities)))
        print("\n--- Banner ANTES ---")
        print(bonito(m.get_config(source="running", filter=FILTRO_BANNER).xml))
        respuesta = m.edit_config(target="running", config=CONFIG_BANNER)
        print("edit-config:", "OK" if respuesta.ok else "ERROR")
        print("\n--- Banner DESPUES ---")
        print(bonito(m.get_config(source="running", filter=FILTRO_BANNER).xml))
