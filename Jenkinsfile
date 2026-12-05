pipeline {
  agent {label 'linux'}
  stages {
    stage('CheckOut') {
      steps {
        echo 'Code came from the GIT'
        sh 'ls -l'
      }
    }
    stage ('Build') {
      steps {
        echo 'Building Start'
        sh 'bash hello.sh'
      }
    }
    stage ('test') {
      environment {
        MY_SECRET = credentials('my-secret')
      }
      steps {
        sh 'echo "secret value: ${MY_SECRET}"'
        sh 'echo "LENGTH: ${#MY_SECRET}"'
        echo 'testing completed'
      }
    }
  }
  post {
    always {
      echo 'Pipeline Completed'
    }
    success {
      echo 'Pipeline runs successfully'
    }
    failure {
      echo 'Pipeline Failed!!Check It Out'
    }
  }
}
      
