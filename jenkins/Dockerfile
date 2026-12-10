# Jenkins para la DEVASC VM (lab 6.3.6). Version LTS compatible con Docker 19.03.
FROM jenkins/jenkins:2.346.3-lts-jdk11
# Plugins minimos: Pipeline, Git y uso de credenciales
RUN jenkins-plugin-cli --plugins workflow-aggregator git credentials-binding
# Laboratorio local: sin asistente inicial y permitiendo clonar el repo local
ENV JAVA_OPTS="-Djenkins.install.runSetupWizard=false -Dhudson.plugins.git.GitSCM.ALLOW_LOCAL_CHECKOUT=true"
