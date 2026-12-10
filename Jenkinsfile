// Pipeline CI/CD de NetAuto G7 (basado en el lab 6.3.6)
// Jenkins corre en Docker dentro de la DEVASC VM con acceso a /var/run/docker.sock.
// Credenciales guardadas en Jenkins (Manage Jenkins > Credentials), nunca en el codigo:
//   webex-token y webex-room (tipo "Secret text")
pipeline {
    agent any
    stages {
        stage('Preparacion') {
            steps {
                echo 'Codigo descargado desde GitHub'
                sh 'ls -la'
            }
        }
        stage('Pruebas') {
            steps {
                // flake8 + pytest dentro de un contenedor de Python
                sh 'docker build -t netauto-test -f Dockerfile.test .'
                sh 'docker run --rm netauto-test'
            }
        }
        stage('Construir panel') {
            steps {
                sh './panel.sh'
            }
        }
        stage('Probar panel') {
            steps {
                sh 'sleep 5'
                // 172.17.0.1 = la VM vista desde el contenedor de Jenkins
                sh 'curl -s http://172.17.0.1:5050/salud | grep ok'
                sh 'curl -s http://172.17.0.1:5050/ | grep "NetAuto G7"'
            }
        }
    }
    post {
        success { script { avisarWebex("Build #${env.BUILD_NUMBER} de NetAuto G7: EXITOSO") } }
        failure { script { avisarWebex("Build #${env.BUILD_NUMBER} de NetAuto G7: FALLO") } }
    }
}

def avisarWebex(String texto) {
  try {
    withCredentials([string(credentialsId: 'webex-token', variable: 'TOKEN'),
                     string(credentialsId: 'webex-room', variable: 'SALA')]) {
        sh """
            curl -s -o /dev/null -w 'Webex HTTP %{http_code}\\n' -X POST https://webexapis.com/v1/messages \
                 -H "Authorization: Bearer \$TOKEN" -H 'Content-Type: application/json' \
                 -d '{"roomId": "'\$SALA'", "text": "${texto}"}'
        """
    }
  } catch (err) {
    echo "Webex no configurado en Jenkins (credenciales webex-token / webex-room): ${err}"
  }
}
