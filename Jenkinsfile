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
            agent {
                docker {
                    image 'python:3.12-slim'
                    args '-e HOME=/tmp'
                }
            }
            steps {
                sh '''
                    rm -rf test-reports
                    pip install --user unittest-xml-reporting
                    python -m xmlrunner discover -o test-reports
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
        stage('Docker Build') {
            steps {
                sh 'docker build -t calculator:${BUILD_NUMBER} .'
                sh 'docker run --rm calculator:${BUILD_NUMBER}'
            }
        }
        stage('Approval') {
            when {branch 'main'}
            steps {
                input message: 'Shall we Proceed?', ok: 'YES'
            }
        }
        stage('Deploy') {
            when {branch 'main'}
            steps {
                sh 'mkdir -p /tmp/deploy'
                sh 'cp calculator.zip /tmp/deploy/'
                echo 'Deploy ho gaya'
            }
        }
         stage('Push to Docker Hub') {
            when {branch 'main'}
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASS'
                )]) {
                    sh 'echo "$DOCKER_PASS" | docker login -u "$DOCKER_USER" --password-stdin'
                    sh 'docker tag calculator:${BUILD_NUMBER} $DOCKER_USER/calculator:${BUILD_NUMBER}'
                    sh 'docker push $DOCKER_USER/calculator:${BUILD_NUMBER}'
                }
            }
        }
    }
    post {
        success { echo 'Sab tests pass!' }
        failure { echo 'Kuch toot gaya, check karo!' }
    }
}
