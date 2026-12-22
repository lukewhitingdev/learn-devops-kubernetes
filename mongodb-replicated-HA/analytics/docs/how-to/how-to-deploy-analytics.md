# How to deploy analytics (OTLP collector, Prometheus, Loki, Grafana)
From the `analytics/` folder (order matters - configs before replicas):

1. Configs:
```
kubectl apply -f configs/otlp-collector-config.yaml
kubectl apply -f configs/prometheus-config.yaml
kubectl apply -f configs/loki-config.yaml
kubectl apply -f configs/grafana-datasources.yaml
kubectl apply -f configs/grafana-dashboard-provisioning.yaml
kubectl apply -f configs/grafana-auth.yaml
kubectl apply -f configs/grafana-mongodb-replset-dashboard.yaml
```

2. Volumes:
```
kubectl apply -f volumes/prometheus-pvc.yaml
kubectl apply -f volumes/loki-pvc.yaml
```

3. Replicas:
```
kubectl apply -f replicas/otlp-rs.yaml
kubectl apply -f replicas/prometheus-rs.yaml
kubectl apply -f replicas/loki-rs.yaml
kubectl apply -f replicas/grafana-rs.yaml
```

4. Services:
```
kubectl apply -f services/prometheus-service.yaml
kubectl apply -f services/loki-service.yaml
kubectl apply -f services/grafana-service.yaml
```

## Use Grafana
```
kubectl port-forward svc/grafana-service 3000:3000
```
Open http://localhost:3000 and log in with the credentials in `configs/grafana-auth.yaml` (currently `admin` / `admin`).

## Teardown
```
kubectl delete -f services/grafana-service.yaml
kubectl delete -f services/loki-service.yaml
kubectl delete -f services/prometheus-service.yaml
kubectl delete -f replicas/grafana-rs.yaml
kubectl delete -f replicas/loki-rs.yaml
kubectl delete -f replicas/prometheus-rs.yaml
kubectl delete -f replicas/otlp-rs.yaml
kubectl delete -f volumes/loki-pvc.yaml
kubectl delete -f volumes/prometheus-pvc.yaml
kubectl delete -f configs/otlp-collector-config.yaml
kubectl delete -f configs/prometheus-config.yaml
kubectl delete -f configs/loki-config.yaml
kubectl delete -f configs/grafana-datasources.yaml
kubectl delete -f configs/grafana-dashboard-provisioning.yaml
kubectl delete -f configs/grafana-auth.yaml
kubectl delete -f configs/grafana-mongodb-replset-dashboard.yaml
```