# Imagen del panel web (como en el lab 6.2.7)
FROM python:3.8-slim
RUN pip install --no-cache-dir flask
RUN useradd -m miapp
COPY panel/templates /home/miapp/templates/
COPY panel/panel_app.py /home/miapp/
COPY reportes/ /home/miapp/reportes/
USER miapp
EXPOSE 5050
CMD ["python3", "/home/miapp/panel_app.py"]
