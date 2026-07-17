pipeline {
    agent any

    options {
        timestamps()
        buildDiscarder(logRotator(numToKeepStr: '20'))
        disableConcurrentBuilds()
    }

    environment {
        IMAGE_NAME = 'devsecops-api'
        IMAGE_TAG = "${env.BUILD_NUMBER}-${env.GIT_COMMIT.take(7)}"
    }

    stages {
        stage('Checkout') {
            steps { checkout scm }
        }

        stage('Install') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt -r requirements-dev.txt
                '''
            }
        }

        stage('Lint and Test') {
            steps {
                sh '''
                    . .venv/bin/activate
                    ruff check .
                    black --check .
                    pytest -q
                '''
            }
        }

        stage('Build Container') {
            steps {
                sh 'docker build -f docker/Dockerfile -t ${IMAGE_NAME}:${IMAGE_TAG} .'
            }
        }

        stage('Security Scan') {
            steps {
                sh '''
                    trivy image --exit-code 1 --ignore-unfixed --severity CRITICAL,HIGH ${IMAGE_NAME}:${IMAGE_TAG}
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'docs/**/*.md', allowEmptyArchive: true
            cleanWs()
        }
    }
}
