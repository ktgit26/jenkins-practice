pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps {
                sh 'ls -l'
            }
        }
        stage('Build') {
            steps {
                sh 'python3 -m py_compile app.py'
                echo 'Code compile ho gaya, syntax sahi hai'
            }
        }
       stage('Test') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install unittest-xml-reporting
                    python3 -m xmlrunner discover -o test-reports
                '''
            }
            post {
                always {
                    junit 'test-reports/*.xml'
                }
            }
        }
    }
    post {
        success { echo 'Sab tests pass!' }
        failure { echo 'Kuch toot gaya, check karo!' }
    }
}
