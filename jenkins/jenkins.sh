#!/bin/bash
# Levanta Jenkins en Docker como en el lab 6.3.6 (con acceso al Docker de la VM).
# seccomp=unconfined: Docker 19.03 de la DEVASC VM no soporta las imagenes Debian nuevas.
set -e
docker rm -f jenkins_server 2>/dev/null || true
docker run -d -u root -p 8080:8080 --name jenkins_server \
  --security-opt seccomp=unconfined \
  -e JAVA_OPTS="-Djenkins.install.runSetupWizard=false -Dhudson.plugins.git.GitSCM.ALLOW_LOCAL_CHECKOUT=true" \
  -v jenkins-data:/var/jenkins_home \
  -v "$(which docker)":/usr/bin/docker \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -v "$HOME":/home \
  jenkins/jenkins:lts-jdk17
# Plugins minimos: Pipeline, Git y credenciales; luego reinicio
docker exec jenkins_server jenkins-plugin-cli --plugins workflow-aggregator git credentials-binding
docker restart jenkins_server
echo "Jenkins en http://localhost:8080"
