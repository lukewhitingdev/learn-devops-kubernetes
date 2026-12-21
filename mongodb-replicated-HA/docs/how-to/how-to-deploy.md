# How to deploy

1. Apply `configmap.yaml`
2. Apply `headless-service.yaml`, this allows the mongoDB pods to communicate with eachother
3. Apply `secret.yaml`, this holds the keyfile the members use to authenticate each other (required when auth + replica set are both on)
4. Apply `statefulset.yaml`, this deploys the pods under a `StatefulSet`
5. Apply `client-service.yaml`, this allows ingress to the mongoDB pods