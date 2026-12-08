pipeline {
  agent any
  environment { IMAGE = "YOURNAME/docker-demo" }
  stages {
    stage('Checkout') { steps { checkout scm } }
    stage('Docker Build') { steps { sh 'docker build -t $IMAGE:${BUILD_NUMBER} ./app' } }
    stage('Push') {
      steps {
        withCredentials([usernamePassword(credentialsId: 'dockerhub', usernameVariable: 'U', passwordVariable: 'PW')]) {
          sh 'echo $PW | docker login -u $U --password-stdin'
          sh 'docker push $IMAGE:${BUILD_NUMBER}'
        }
      }
    }
  }
}
