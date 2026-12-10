#!/bin/bash
# Construye y ejecuta el contenedor del panel (como sample-app.sh del lab 6.3.6)
set -e
docker build -t netauto-panel .
docker rm -f netauto-panel 2>/dev/null || true
docker run -d -p 5050:5050 --name netauto-panel netauto-panel
docker ps --filter name=netauto-panel
