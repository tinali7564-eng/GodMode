# Ideology Audit - MVP

This repository contains a minimal skeleton for the Ideology Audit MVP: a FastAPI backend and a mock ML inference service, plus a Helm chart for OKE deployment.

Quick start (local):

1. Build backend image:
   docker build -t ideology-audit-backend:latest -f backend/Dockerfile ./backend
2. Build ml image:
   docker build -t ideology-audit-ml:latest -f backend/ml_service/Dockerfile ./backend
3. Run locally (backend expects ML service at http://ml:8080):
   docker run --rm -p 8080:8080 ideology-audit-backend:latest

Helm:
  helm install my-audit ./helm/backend

Helm usage examples (override image tags and enable ingress):
  # Install with default values (uses values.yaml)
  helm install my-audit ./helm/backend --namespace ideology-audit --create-namespace

  # Override backend image tag and ml image tag
  helm install my-audit ./helm/backend \
    --namespace ideology-audit --create-namespace \
    --set image.backend.tag=v0.1.0 \
    --set image.ml.tag=v0.1.0

  # Enable ingress and set host
  helm install my-audit ./helm/backend \
    --namespace ideology-audit --create-namespace \
    --set ingress.enabled=true \
    --set ingress.host=audit.example.com

Notes:
- This is a starting point. Replace the mock inference with a real model, add OIDC SSO, and secure secrets via OCI Vault or Kubernetes Secrets.

Helm production deploy example:
  # Install or upgrade using the production example values
  helm upgrade --install my-audit ./helm/backend \
    --namespace ideology-audit --create-namespace \
    -f helm/backend/values-prod.yaml

  # If using a private GHCR registry, ensure the ghcr-registry-secret exists in the namespace
  kubectl create secret docker-registry ghcr-registry-secret \
    --docker-server=ghcr.io \
    --docker-username=<GHCR_USERNAME> \
    --docker-password=<GHCR_PAT> \
    --namespace=ideology-audit


CI / GHCR notes:
- The provided GitHub Actions workflow builds and pushes images using docker/build-push-action. By default it pushes to the repository owner namespace on GitHub Container Registry (ghcr.io).
- To push to ghcr.io from Actions, set up permissions or use the default GITHUB_TOKEN. For cross-organization or finer control, create a PAT with write:packages scope and store it in repository secrets as GHCR_PAT.
- Example tag format: ghcr.io/<OWNER>/ideology-audit-backend:latest
- Ensure the registry is accessible to your OKE cluster and configure imagePullSecrets if using a private registry.
