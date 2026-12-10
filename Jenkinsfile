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
        GITOPS_PATH   = 'base/deployment.yaml'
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

                echo "Docker Image Tag: ${IMAGE_TAG}"
            }
        }

        stage('Python Validation') {
            steps {
                sh '''
                    set -e

                    python3 -m py_compile app.py

                    rm -rf __pycache__

                    echo "Python validation successful."
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    set -e

                    docker build \
                      -t ${DOCKER_USER}/${IMAGE_NAME}:${IMAGE_TAG} .

                    echo "Docker image build successful."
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
                        set -eu
                        set +x

                        echo "$DH_TOKEN" | docker login \
                          -u "$DH_USER" \
                          --password-stdin

                        docker push \
                          ${DOCKER_USER}/${IMAGE_NAME}:${IMAGE_TAG}

                        docker logout

                        echo "Docker image pushed successfully."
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

                        # Clean previous GitOps workspace
                        rm -rf gitops-repo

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

                        # Clone GitOps repository
                        git clone \
                          --branch "$GITOPS_BRANCH" \
                          "https://github.com/$GITOPS_REPO.git" \
                          gitops-repo

                        cd gitops-repo

                        # Update Kubernetes deployment image
                        sed -i -E \
                          "s|(^[[:space:]]*image:[[:space:]]*).*$|\\1${DOCKER_USER}/${IMAGE_NAME}:${IMAGE_TAG}|" \
                          "$GITOPS_PATH"

                        echo "Updated Docker image:"
                        grep 'image:' "$GITOPS_PATH"

                        # Git configuration
                        git config user.name "Jenkins CI"
                        git config user.email "jenkins@example.com"

                        # Commit and push
                        git add "$GITOPS_PATH"

                        if git diff --cached --quiet; then
                            echo "No GitOps changes to commit."
                        else
                            git commit -m "Update Flask image to ${IMAGE_TAG}"

                            git push origin "$GITOPS_BRANCH"
                        fi

                        echo "GitOps repository update completed."
                    '''
                }
            }
        }
    }

    post {
        success {
            echo '''
            ==================================
            PIPELINE SUCCESS
            ==================================
            Application checkout completed.
            Python validation passed.
            Docker image built.
            Docker image pushed.
            GitOps repository updated.
            Argo CD can now sync the changes.
            ==================================
            '''
        }

        failure {
            echo 'PIPELINE FAILED: Check Console Output.'
        }

        always {
            echo 'Jenkins pipeline execution completed.'
        }
    }
}
