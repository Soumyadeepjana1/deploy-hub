pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
        skipDefaultCheckout(true)
    }

    environment {
        DOCKER_USER   = 'soumyadeep7872'
        IMAGE_NAME    = 'flask-website'

        GITOPS_REPO   = 'Soumyadeepjana1/gitops-for-deployhub'
        GITOPS_BRANCH = 'master'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Generate Image Tag') {
            steps {
                script {
                    env.IMAGE_TAG = sh(
                        script: 'git rev-parse --short=8 HEAD',
                        returnStdout: true
                    ).trim()
                }

                echo "Image Tag: ${IMAGE_TAG}"
            }
        }

        stage('Python Validation') {
            steps {
                sh '''
                    python3 -m py_compile app.py
                    rm -rf __pycache__
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build \
                      -t ${DOCKER_USER}/${IMAGE_NAME}:${IMAGE_TAG} .
                '''
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DH_USER',
                        passwordVariable: 'DH_TOKEN'
                    )
                ]) {
                    sh '''
                        set +x
                        echo "$DH_TOKEN" | docker login \
                          -u "$DH_USER" --password-stdin

                        docker push \
                          ${DOCKER_USER}/${IMAGE_NAME}:${IMAGE_TAG}

                        docker logout
                    '''
                }
            }
        }

        stage('Update GitOps Repository') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'github-gitops-credentials',
                        usernameVariable: 'GIT_USERNAME',
                        passwordVariable: 'GIT_PASSWORD'
                    )
                ]) {
                    sh '''
                        set -eu
                        set +x

                        ASKPASS_FILE="$(mktemp)"
                        trap 'rm -f "$ASKPASS_FILE"' EXIT

                        cat > "$ASKPASS_FILE" <<'EOF'
#!/bin/sh
case "$1" in
    *Username*) printf '%s\\n' "$GIT_USERNAME" ;;
    *Password*) printf '%s\\n' "$GIT_PASSWORD" ;;
esac
EOF

                        chmod 700 "$ASKPASS_FILE"

                        export GIT_ASKPASS="$ASKPASS_FILE"
                        export GIT_TERMINAL_PROMPT=0

                        git clone \
                          --branch "$GITOPS_BRANCH" \
                          "https://github.com/$GITOPS_REPO.git" \
                          gitops-repo

                        cd gitops-repo

                        sed -i -E \
                          "s|(^[[:space:]]*image:[[:space:]]*).*$|\\1${DOCKER_USER}/${IMAGE_NAME}:${IMAGE_TAG}|" \
                          base/deployment.yaml

                        echo "Updated deployment image:"
                        grep 'image:' base/deployment.yaml

                        git config user.name "Jenkins CI"
                        git config user.email "jenkins@example.com"

                        git add base/deployment.yaml

                        if git diff --cached --quiet; then
                            echo "No GitOps changes to commit."
                        else
                            git commit -m "Update Flask image to ${IMAGE_TAG}"
                            git push origin "$GITOPS_BRANCH"
                        fi
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: Docker image pushed and GitOps repository updated.'
        }

        failure {
            echo 'FAILURE: Check the Jenkins Console Output.'
        }

        always {
            echo 'Pipeline execution completed.'
        }
    }
}
