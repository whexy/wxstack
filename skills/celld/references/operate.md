# Operate a fleet

For an agent that runs or changes the user's nodes. celld v0.6.3 is a beta;
read its [limitations](https://celld.dev/docs/limitations/) and
[security](https://celld.dev/docs/security/) pages before exposing a fleet.

## Start a node

```sh
celld --bucket "$CELLD_BUCKET" --endpoint "$S3_ENDPOINT" --region "$AWS_REGION" \
  --listen 0.0.0.0:8080 --internal-listen <private-ip>:8081 --advertise <private-ip>:8081
```

- The **public listener** (`--listen`) serves the Worker over plain HTTP.
  Terminate TLS in a proxy in front of it. Its health path is
  `/.well-known/celld/health`: 503 while draining or before the node settles.
- The **internal listener** carries peer traffic and an operator API, mostly
  without authentication and without TLS. Keep it on a private network or an
  encrypted overlay, never public. `--advertise` is the address peers use
  for it.
- Nodes find each other through leases in the bucket; there is no join step.
  Every node needs the same bucket settings and its own advertised address.
- Deploy at least once before the first node starts.

A node keeps its working files in `CELLD_WATCH`; the bucket holds everything
durable, so a node's disk can be lost. Give the bucket's credentials access
to this fleet only.

## Write latency

A write is acknowledged once it is durable. One node proves that by
uploading to the bucket, one storage round trip per write. With two or more
nodes, a write is durable once a peer holds it on disk, which is much faster.
Run at least two nodes, three to keep that while one restarts.

## Capacity

celld does not scale itself; whatever runs the nodes adds and removes them.
On the internal listener, `GET /state` reports live counters. Add a node
when `capacity_waiting` is positive or a node reports `pressured`. Remove one
only when every remaining node has memory headroom.

celld balances cells across nodes by count, but moves only hibernated ones.
`CELLD_IDLE_EVICT_S` makes idle cells hibernate, so they can move.

## Roll out and stop

A node shuts down gracefully on SIGTERM: it stops taking requests and hands
its cells to the other nodes, within `CELLD_SHUTDOWN_TOTAL_MS` (40 s). Set the
orchestrator's stop grace above that. Roll one node at a time, and wait for
the new one to report healthy and for `celld diagnose` to show `restoring=0`
on every node before the next.

A node that cannot renew its lease logs `SELF-FENCE:` and exits with code 3;
the orchestrator should restart it.

## Upgrade

Read the [upgrade notes](https://celld.dev/docs/#upgrade-notes) for every
release between the current and the target version. Each is one of:

- **Rolling**: replace nodes one at a time.
- **Stop all**: stop every node, then start the new version. Mixed versions
  must never share the fleet; some can lose acknowledged writes.

Move the CLI to the same version with the nodes. Only the latest release
gets security fixes.

## Storage growth

Each activation of a cell can add a new prefix in the bucket. Old ones are
deleted only when `CELLD_LTX_RETENTION_SECS` is set (epoch GC). `celld cell gc
--dry-run` shows what that would delete.
