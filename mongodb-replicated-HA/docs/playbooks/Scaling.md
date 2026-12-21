# Scaling

Scaling a replica set has two layers: the StatefulSet (pods + PVCs) and the
MongoDB replica set config (which members actually talk to each other).
Changing one does NOT change the other - that is the drift the configmap
comment warns about.

## Scaling UP
1. Update `statefulset.yaml` -> `spec.replicas` and apply it
   - the new pod (mongodb-N) starts mongod with `--replSet` but is NOT a
     member of the replica set yet. Existing pods are untouched.
2. From the CURRENT PRIMARY, add the member (find it first with
   `rs.status()`, membership changes must run on the primary):
   ```bash
   kubectl exec -it mongodb-<primary-ordinal> -- mongosh -u admin -p password123 --authenticationDatabase admin --eval 'rs.add("mongodb-N.mongodb-headless.default.svc.cluster.local:27017")'
   ```
   - the fresh member initial-syncs all data automatically, so its empty PVC
     is fine
3. `configmap.yaml`'s `init.js` is only the seed script for a FRESH cluster's
   first `rs.initiate()`. Re-applying the configmap does nothing to a running
   replica set - keep it updated anyway so a fresh deploy matches your scale.

## Scaling DOWN
1. FIRST remove the member from the replica set (from the primary):
   ```bash
   kubectl exec -it mongodb-<primary-ordinal> -- mongosh -u admin -p password123 --authenticationDatabase admin --eval 'rs.remove("mongodb-N.mongodb-headless.default.svc.cluster.local:27017")'
   ```
2. THEN update `statefulset.yaml` -> `spec.replicas` and apply it
   - if you skip step 1 the RS config keeps listing a pod that no longer
     exists: a "ghost" member. Majority math still counts ghosts
     (n members -> majority = n/2 + 1), so the cluster can lose the ability
     to hold elections even though every real pod is healthy
3. Keep `configmap.yaml`'s `init.js` in sync for fresh installs.