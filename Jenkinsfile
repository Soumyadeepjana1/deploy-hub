pipeline {
    agent any

    environment {
        DOCKERHUB_CREDENTIALS = credentials('dockerhub-credentials')
        GITHUB_CREDENTIALS   = credentials('github-credentials')
        IMAGE_NAME           = 'soumyadeepjana1/flask-website'
        IMAGE_TAG            = "${BUILD_NUMBER}"
        GITOPS_REPO          = 'https://github.com/Soumyadeepjana1/gitops-for-deployhub.git'
        GITOPS_DIR           = 'gitops-for-deployhub'
        DEPLOYMENT_FILE      = "${GITOPS_DIR}/flask-gitops/base/deployment.yaml"
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Pulling application code from GitHub'
                checkout scm
            }
        }

        stage('Test') {
            steps {
                echo 'Running website test'
                sh 'python3 -m py_compile app.py'
                sh 'python3 -c "from app import app; c = app.test_client(); r = c.get(\'/\'); assert r.status_code == 200, r.status_code; print(\'Homepage OK\')"'
            }
        }

        stage('Build') {
            steps {
                echo 'Building Docker image'
                sh 'docker build -t ${IMAGE_NAME}:${IMAGE_TAG} .'
            }
        }

        stage('Login') {
            steps {
                echo 'Authenticating with Docker Hub'
                sh 'echo "$DOCKERHUB_CREDENTIALS_PSW" | docker login -u "$DOCKERHUB_CREDENTIALS_USR" --password-stdin'
            }
        }

        stage('Push') {
            steps {
                echo 'Pushing image to Docker Hub'
                sh 'docker push ${IMAGE_NAME}:${IMAGE_TAG}'
            }
        }

        stage('GitOps Clone') {
            steps {
                echo 'Cloning GitOps repository'
                sh '''
                    rm -rf "${GITOPS_DIR}"
                    git clone "https://${GITHUB_CREDENTIALS_USR}:${GITHUB_CREDENTIALS_PSW}@${GITOPS_REPO#https://}" "${GITOPS_DIR}"
                '''
            }
        }

        stage('Update Tag') {
            steps {
                echo 'Updating image tag in deployment manifest'
                sh '''
                    sed -i "s|image:.*|image: ${IMAGE_NAME}:${IMAGE_TAG}|g" "${DEPLOYMENT_FILE}"
                    grep "image:" "${DEPLOYMENT_FILE}"
                '''
            }
        }

        stage('Git Push') {
            steps {
                echo 'Pushing updated manifest to GitHub'
                sh '''
                    cd "${GITOPS_DIR}"
                    git config user.name "jenkins-ci"
                    git config user.email "jenkins-ci@localhost"
                    git add "${DEPLOYMENT_FILE#${GITOPS_DIR}/}"
                    git commit -m "Update image tag to ${IMAGE_TAG}"
                    git push origin HEAD
                '''
            }
        }
    }

    post {
        always {
            sh 'docker logout || true'
        }
        success {
            echo "Deployment complete. Image ${IMAGE_NAME}:${IMAGE_TAG} published."
        }
        failure {
            echo 'Pipeline failed.'
        }
    }
}
