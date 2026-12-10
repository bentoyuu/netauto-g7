# Imagen del panel web (como en el lab 6.2.7)
# buster: compatible con Docker 19.03 de la DEVASC VM (las imagenes nuevas fallan con "can't start new thread")
FROM python:3.8-slim-buster
RUN pip install --no-cache-dir --progress-bar off flask
RUN useradd -m miapp
COPY panel/templates /home/miapp/templates/
COPY panel/panel_app.py /home/miapp/
COPY reportes/ /home/miapp/reportes/
USER miapp
EXPOSE 5050
CMD ["python3", "/home/miapp/panel_app.py"]
