# How to connect

## Requires
- Deployed app: `How-to-deploy.md`
- `mongoDB compass` installed locally
- The `client-service` to be portforwarded to `27017` on host. Using: `kubectl port-forward svc/client-service 27017:27017`

## No auth
With auth disabled (no `MONGO_INITDB_*` env vars, no keyfile) just connect with no credentials.

### MongoDB Compass
1. Open Compass
2. Create a new connection with connection string: `mongodb://admin:password123@localhost:27017/?authSource=admin`
3. Connect
4. Click the three dots (`...`) on the connection and select `Connection Info` and verify it says `Cluster Replica rs0 3 Nodes`


## Troubleshooting on Windows
On windows you can fail to connect due to not being able to resolve the DNS query for `mongodb-0.mongodb-headless.default.svc.cluster.local`

To fix this, edit your hosts file like below.

Add (elevated PowerShell):
```powershell
Add-Content -Path $env:SystemRoot\System32\drivers\etc\hosts -Value @"
127.0.0.1 mongodb-0.mongodb-headless.default.svc.cluster.local
127.0.0.2 mongodb-1.mongodb-headless.default.svc.cluster.local
127.0.0.3 mongodb-2.mongodb-headless.default.svc.cluster.local
"@
```