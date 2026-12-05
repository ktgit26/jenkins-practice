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
                sh 'python3 -m unittest -v'
            }
        }
    }
    post {
        success { echo 'Sab tests pass!' }
        failure { echo 'Kuch toot gaya, check karo!' }
    }
}
