pipeline {
  agent any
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
      steps {
        echo 'testing completed'
      }
    }
  }
}
      
