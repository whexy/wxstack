# Data tools

celld replaces `wrangler kv`, `r2`, `d1` and `queues` with its own commands.
All of them take the fleet's bucket (`--bucket` or `CELLD_BUCKET`, plus the
endpoint and credentials) and none of them reach `celld dev`'s local store.
Run `celld <command> --help` for every option.

| Command                                | Reaches                                                           |
| -------------------------------------- | ----------------------------------------------------------------- |
| `celld r2 get\|head\|put\|delete\|list` | The bucket directly; works with no node running                   |
| `celld cell list`                      | The bucket directly                                               |
| `celld kv get\|put\|delete\|list\|info` | A node's internal listener, found through the bucket's node leases |
| `celld d1 execute\|migrations`         | A node's internal listener                                        |
| `celld queue info\|peek\|purge\|pause\|resume\|redrive` | A node's internal listener                       |

The commands that reach a node work only from a machine that reaches the
nodes' advertised internal addresses, usually inside the fleet's private
network.

## Common tasks

Run D1 migrations from the project directory; the first argument is the
`database_name`. celld records applied files in a `d1_migrations` table, as
Wrangler does:

```sh
celld d1 migrations list app
celld d1 migrations apply app
celld d1 execute app --command "SELECT count(*) FROM notes"
```

The first argument of `celld r2` is the `bucket_name`, not the binding.
`--metadata` becomes `customMetadata`:

```sh
celld r2 put media cover.jpg --path cover.jpg --content-type image/jpeg
celld r2 head media cover.jpg --json
```

`celld kv bulk put` and `bulk get` use Wrangler's bulk file format, so a
Wrangler export imports as is. `list` commands print at most 1000 keys and
the `--after` that continues on stderr; `--all` reads everything.

`celld cell list` prints one `Class:ID` line per Durable Object that has
received an event. KV namespaces, D1 databases and queues appear as classes
whose names start with `__`.

## A throwaway local fleet

To test migrations, the data commands or a deploy without touching the
user's fleet, run a one-node fleet on a local MinIO. MinIO is unmaintained
upstream and some package sets mark it insecure: bind it to loopback, and
delete it after. Avoid MinIO `RELEASE.2025-09-06T17-38-46Z`, which rejects
the first deploy.

```sh
MINIO_ROOT_USER=celldtest MINIO_ROOT_PASSWORD=celldtest-pass \
  minio server <data-dir> --address 127.0.0.1:39100 --console-address 127.0.0.1:39101 &
mc alias set local http://127.0.0.1:39100 celldtest celldtest-pass
mc mb local/fleet

export AWS_ACCESS_KEY_ID=celldtest AWS_SECRET_ACCESS_KEY=celldtest-pass \
  AWS_REGION=us-east-1 S3_ENDPOINT=http://127.0.0.1:39100 CELLD_BUCKET=s3://fleet
celld deploy .
CELLD_WATCH=<node-dir> celld --listen 127.0.0.1:39180 &
curl http://127.0.0.1:39180/.well-known/celld/health
```

Deploy before you start the node. Every command on this page then works
against `s3://fleet`, and the node's log shows `cell_console` lines with
`RUST_LOG=warn,cell_console=info`. A single node waits for the bucket on
every write, so it is slower than a real fleet.

Stop the node and wait for it to exit before you stop MinIO; a node that
loses its bucket fences itself and exits with code 3. Then delete
`<data-dir>` and `<node-dir>`.
