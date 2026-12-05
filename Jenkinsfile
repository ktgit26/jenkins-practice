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
    stage('Tests') {
            parallel {
                stage('Unit Test') {
                    steps {
                        echo 'Unit tests chal rahe hain...'
                        sleep 10
                    }
                }
                stage('Security Scan') {
                    steps {
                        echo 'Security scan chal raha hai...'
                        sleep 10
                    }
                }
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
      
