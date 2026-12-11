# NetAuto G7 – Automatización de red Cisco

Proyecto de la unidad didáctica **DevOps: fundamentos** (IDAT, Bloque 2). Cada script aplica un
laboratorio del curso DevNet Associate (DEVASC) y se ejecuta en la **DEVASC VM**.

| Archivo | Qué hace | Laboratorio base |
|---|---|---|
| `sdn_inventario.py` | Ticket + inventario del controlador SDN | 8.8.3 (Packet Tracer) |
| `dnac_inventario.py` | Inventario de Cisco DNA Center | 8.8.3 (mismo patrón) |
| `meraki_inventario.py` | Inventario de Meraki Dashboard | API Meraki v1 |
| `restconf_consulta.py` | Interfaces del CSR1kv por RESTCONF | 8.3.7 |
| `restconf_config.py` | Crea Loopback1 por RESTCONF (PUT) | 8.3.7 |
| `netconf_config.py` | Banner MOTD por NETCONF (edit-config) | 8.3.6 |
| `webex_notificar.py` | Mensajes en un espacio de Webex | 8.6.7 |
| `reporte.py` | Reporte JSON, CSV y HTML | — |
| `main.py` | Inventario → reporte → aviso Webex | — |
| `panel/` + `Dockerfile` | Panel web Flask en contenedor | 6.2.7 |
| `Jenkinsfile` | Pruebas, build y prueba del panel | 6.3.6 |
| `ansible/` | Respaldo y configuración del router | 7.4.7 |

## Uso en la DEVASC VM

```bash
pip3 install -r requirements.txt
cp .env.example .env          # completar credenciales (no se sube a GitHub)
python3 sdn_inventario.py     # con Packet Tracer abierto (lab 8.8.3)
python3 main.py sdn           # inventario + reporte + Webex
./panel.sh                    # panel en http://localhost:5050
pytest -v                     # pruebas
cd ansible && ansible-playbook backup_router.yaml --ask-vault-pass
```

## Credenciales

* `.env` está en `.gitignore`; se publica solo `.env.example`.
* La clave del router para Ansible está cifrada con `ansible-vault`.
* En Jenkins el token de Webex se guarda como credencial *Secret text*.
