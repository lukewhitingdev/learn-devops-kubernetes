# How to deploy

1. Apply `configmap.yaml` — this is init.js, which initiates the replica set and also creates the monitoring user the exporter logs in with
2. Apply `headless-service.yaml`, this allows the mongoDB pods to communicate with eachother
3. Apply `secret.yaml`, this holds the keyfile the members use to authenticate each other (required when auth + replica set are both on)
4. Apply `exporter-secret.yaml`, this holds the password for the exporter monitoring user (consumed by init.js when creating the user, and by the exporter sidecar when logging in)
5. Apply `statefulset.yaml`, this deploys the pods under a `StatefulSet`. Each pod runs mongod plus a `mongodb_exporter` sidecar exposing metrics on `:9216`
6. Apply `client-service.yaml`, this allows ingress to the mongoDB pods
7. Apply `metrics-service.yaml`, a headless service so each pod's exporter can be reached/scraped separately (see `how-to/how-to-export-metrics.md`)