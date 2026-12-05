pipeline {
  agent {label 'linux'}
  parameters {
        choice(name: 'ENVIRONMENT', choices: ['dev', 'qa', 'prod'], description: 'Kahan deploy karna hai?')
        booleanParam(name: 'RUN_TESTS', defaultValue: true, description: 'Tests chalane hain?')
    }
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
      when { expression { params.RUN_TESTS } }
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
    stage('Deploy') {
            steps {
                echo "Deploying to ${params.ENVIRONMENT}"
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
      
