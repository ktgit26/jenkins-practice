pipeline {
  agent any
  stages {
    stage('CheckOut') {
      steps {
        echo 'Code came from the GIT'
        sh 'exit 1'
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
      
