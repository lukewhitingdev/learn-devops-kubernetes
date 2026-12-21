# Tests
- We should document how mmuch read perf is effected with replicas through a load-test, according to mongoDB docs, replica's can increase read perf, I wonder how much
- We should test to see what perf / failover looks like if the primary mongoDB replica fails or dies, does mongoDB handle this? and if it does how much perf is lost?
- Does having a arbiter in the cluster instead of a secondary (PSA) make the fail-over quicker when a primary dies
- Does having 2 secondaries and a arbiter give quicker failover than just 2 secondaries

# MongoDB notes
- Replication setup is one primary node and the rest are secondary, with primary only able to accept write's the rest are read-replicas
- For client drivers, we have to set a specific read-preference when reaching out to MongoDB or else the reads will just go to the primary and not the read-replicas. Docs: https://www.mongodb.com/docs/manual/core/read-preference/


# Reearch TODO
- What kind of load testing software could we use, we are gunna be running the cluster locally so will have to see the trade-offs of sharing the same CPU
- I see that you can select a mongoDB replica as a "arbiter" which doesn't have write or read data it just participates in "elections" when the primary fails, PSA (Primary-Secondary-Arbiter) architecture is not recommended for HA context's since if the primary falls over, the election promotes the secondary but then the new primary doesn't have a secondary since the arbiter cannot be a secondary.

# What we aren't doing 
- Even though stateful-sets are new in K8's i dont fully understand them yet, so we should try doing this with just a bare-bones replica-set and see where we get stuck