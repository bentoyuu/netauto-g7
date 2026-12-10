#!/bin/bash
# Levanta Jenkins en Docker como en el lab 6.3.6 (con acceso al Docker de la VM)
set -e
docker build -t netauto-jenkins jenkins/
docker rm -f jenkins_server 2>/dev/null || true
docker run -d -u root -p 8080:8080 --name jenkins_server \
  -v jenkins-data:/var/jenkins_home \
  -v "$(which docker)":/usr/bin/docker \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -v "$HOME":/home \
  netauto-jenkins
echo "Jenkins en http://localhost:8080"
