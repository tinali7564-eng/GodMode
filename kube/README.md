Kubernetes quick-start for Ideology Audit (OKE)

1) Create namespace:
   kubectl apply -f kube/namespace.yaml

2) Create GHCR image pull secret (recommended method):
   kubectl create secret docker-registry ghcr-registry-secret \
     --docker-server=ghcr.io \
     --docker-username=<GHCR_USERNAME> \
     --docker-password=<GHCR_PAT> \
     --namespace=ideology-audit

3) Deploy backend:
   kubectl apply -f kube/backend-deployment.yaml
   kubectl apply -f kube/service.yaml

4) (Optional) Deploy ingress and TLS:
   kubectl apply -f kube/ingress.yaml

Notes:
- Replace ghcr.io/<OWNER>/ideology-audit-backend:latest with your published image tag.
- For OKE, ensure the cluster nodes can pull from GHCR (use imagePullSecrets or make images public).
- For production, prefer Helm chart with values.yaml for replicas, resources, and secrets.
