# Flask Website with GitOps Deployment

A simple Flask web application packaged as a Docker image, built and deployed
through Jenkins, and managed by Argo CD using a GitOps workflow.

## Project Structure

```
flask-website/
├── app.py
├── requirements.txt
├── Dockerfile
├── Jenkinsfile
└── .dockerignore

flask-gitops/
├── base/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── namespace.yaml
└── argocd/
    └── application.yaml
```

## Repositories

- `flask-website` contains the application source code and build files.
- `flask-gitops` contains the Kubernetes manifests and Argo CD configuration.

GitOps repository: https://github.com/Soumyadeepjana1/gitops-for-deployhub.git

## Application

The web application is a single-file Flask service.

- `app.py` defines the application and serves the homepage.
- `requirements.txt` lists the Python dependencies.
- `Dockerfile` builds the container image.
- `.dockerignore` excludes unnecessary files from the build context.
- `Jenkinsfile` defines the CI pipeline.

### Run Locally

```bash
pip install -r requirements.txt
python app.py
```

The application is available at `http://localhost:5000`.

### Build the Image

```bash
docker build -t flask-website:latest .
```

## Continuous Integration

The `Jenkinsfile` defines the pipeline steps used to build, test, and package
the application, then publish the container image to the registry. The image
tag is updated in the GitOps repository to trigger deployment.

## Kubernetes Deployment

The `flask-gitops/base` directory contains the cluster resources.

- `namespace.yaml` creates the dedicated namespace.
- `deployment.yaml` defines the application deployment.
- `service.yaml` exposes the application within the cluster.
- `argocd/application.yaml` registers the application with Argo CD.

## GitOps Workflow

1. Code changes are pushed to the application repository.
2. Jenkins builds and pushes a new container image.
3. The image reference is updated in the GitOps repository.
4. Argo CD detects the change and syncs the cluster to the declared state.

## Apply Manually

```bash
kubectl apply -f flask-gitops/base/namespace.yaml
kubectl apply -f flask-gitops/base/deployment.yaml
kubectl apply -f flask-gitops/base/service.yaml
kubectl apply -f flask-gitops/argocd/application.yaml
```
