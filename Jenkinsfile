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
                    rm -rf test-reports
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
        stage('Package') {
            steps {
                sh 'zip -r calculator.zip app.py'
            }
            post {
                success {
                    archiveArtifacts artifacts: 'calculator.zip', fingerprint: true
                }
            }
        }
        stage('Approval') {
            steps {
                input message: 'Shall we Proceed?', ok: 'YES'
            }
        }
        stage('Deploy') {
            steps {
                sh 'mkdir -p /tmp/deploy'
                sh 'cp calculator.zip /tmp/deploy/'
                echo 'Deploy ho gaya'
            }
        }
    }
    post {
        success { echo 'Sab tests pass!' }
        failure { echo 'Kuch toot gaya, check karo!' }
    }
}
