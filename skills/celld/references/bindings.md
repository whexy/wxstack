# Bindings

Each binding follows the Cloudflare API, with the differences below. celld
rejects an unsupported binding or config key at deploy, and an unsupported
API at first use. Each binding has a page and a runnable example in the
[celld docs](https://celld.dev/docs/); read it before you use the binding.

None of these exist: Workers AI, Vectorize, Hyperdrive, Browser Rendering,
Email Workers, Analytics Engine, Images. Call a provider's API from the
Worker instead.

## KV

`kv_namespaces: [{ "binding": "KV", "id": "sessions" }]`. The `id` is the
namespace's identity and can be any string; Workers that name one `id` share
it. `preview_id` is ignored.

- Reads are strongly consistent: a namespace is one cell, and every call goes
  to its owner node. `cacheTtl` does nothing.
- Writes to one namespace run one at a time. Keep a write-hot value, such as
  a counter, in a Durable Object.
- Cloudflare's limits hold: 512-byte keys, 25 MiB values, 1024-byte
  metadata, 60-second minimum expiration.

## R2

`r2_buckets: [{ "binding": "R2", "bucket_name": "media" }]`. Objects live in
the fleet bucket under `r2/<bucket_name>/`.

- There is no public bucket URL, presigned URL or S3 endpoint. Serve objects
  through the Worker.
- `uploaded` is a `Date`. Copying an object (with `put`, or `celld r2 put`)
  gives it a new `uploaded`; keep an original time in `customMetadata`.
- A conditional `put` cannot take a streamed body over 8 MiB, and a
  multipart upload cannot resume on another node or after a restart.
- `ssecKey` and `jurisdiction` are unavailable.

## D1

`d1_databases: [{ "binding": "DB", "database_name": "app", "migrations_dir": "migrations" }]`.
The `database_id`, or else the `database_name`, is the identity. celld
creates a database on first use, so a typo opens an empty database without
an error.

- Apply migrations with `celld d1 migrations apply <database_name>` against a
  fleet ([data.md](data.md)). `celld dev` never applies them.
- `prepare()` takes exactly one statement; use `batch()` or `exec()` for
  more. Application SQL cannot use `BEGIN`, `SAVEPOINT`, `ATTACH`, `VACUUM`
  or temporary tables.
- One writer, no read replicas: `withSession()` always reaches the primary.
- A result holds at most 100,000 rows or 32 MiB. `dump()` throws.

## Durable Objects

```jsonc
"durable_objects": { "bindings": [{ "name": "ROOM", "class_name": "Room" }] },
"migrations": [{ "tag": "v1", "new_sqlite_classes": ["Room"] }]
```

- Migrations accept only `tag` and `new_sqlite_classes`. `new_classes`,
  renames, deletes and transfers stop the deploy.
- `idFromName()` derives ids from the Worker `name` and the class name.
  Renaming either reaches new, empty objects.
- An object keeps nothing in memory across hibernation, a move to another
  node or a switch to a new version; its constructor runs again.
- An object changes node when its node stops or drains, or when rebalancing
  moves it while hibernated. Its hibernatable WebSockets then close with
  1012 (some 1006), so clients must reconnect and resume: give each
  operation an id the client can resend. `webSocketClose` does not run for
  them, so clean up per-socket state on a later event too.
- A new version keeps hibernatable WebSockets open, but in v0.6.3 they can
  go silent after it ([runtime.md](runtime.md#websockets)): give long-lived
  sockets an application-level heartbeat with a timeout.
- An outbound WebSocket or TCP socket from an object closes when it moves.
  Store the connection intent and reconnect in a later event.
- A transaction or `blockConcurrencyWhile()` has a 30-second limit; a timeout
  resets the object.
- One object admits at most 64 concurrent fetch events. Over that, callers
  get `503` with `X-Celld-Overload: cell`.
- celld makes no placement promise; `jurisdiction` throws.

## Queues

```jsonc
"queues": {
  "producers": [{ "binding": "JOBS", "queue": "jobs" }],
  "consumers": [{ "queue": "jobs", "max_batch_timeout": 1 }]
}
```

- Delivery is at least once, in no particular order. `message.id` is stable
  across redeliveries; use it as an idempotency key.
- Retries add no backoff; compute a delay from `message.attempts`.
- Only one script consumes a queue. Messages are kept four days.
- Pull consumers and the Queues HTTP API are unavailable; `celld queue`
  inspects, pauses, purges and redrives a queue.

## Workflows

`workflows: [{ "binding": "FLOW", "name": "flow", "class_name": "Flow" }]`.

- `run()` replays from its first line on every step. Put each side effect
  and each value that must stay stable inside `step.do()`, and make each step
  safe to run twice.
- Work outside a step that keeps `run()` pending for 60 seconds fails the
  instance.
- A step result, an event payload and the parameters are each at most 1 MiB.
  Rollback and `ReadableStream` results are unavailable.
- Drive instances through the binding; there is no REST API or `wrangler
  workflows`. Instances are kept 30 days.

## Cron Triggers

`triggers: { "crons": ["*/5 * * * *"] }`, with a `scheduled` handler.

- Cloudflare's dialect, in UTC. Day-of-week numbers run 1-7 from Sunday, so
  `1-5` is Sunday to Thursday; prefer names (`MON-FRI`).
- One run per occurrence across the fleet. Runs of one script never overlap;
  a long run delays the next. Move long work to a queue or a Workflow.
- After downtime, one missed occurrence runs and the rest are skipped.
- A failure retries with backoff until the next occurrence;
  `controller.noRetry()` stops that.

## Static assets

`assets: { "directory": "public", "binding": "ASSETS" }`, plus optionally
`html_handling`, `not_found_handling` and `run_worker_first`; any other key
stops the deploy.

- The binding has `fetch()` only. There is no `env.ASSETS.url()` or other
  helper; link assets by relative path.
- Only `GET` and `HEAD` reach assets; other methods go to the Worker.
- `_headers` and `_redirects` work. `.assetsignore`, symlinks and a
  `_worker.js` entry stop the deploy.
- Responses are not compressed, and default to `Cache-Control: public,
  max-age=0, must-revalidate`; set a long one for hashed files in
  `_headers`.
- At most 20,000 files and 1 GiB per deployment, and 25 MiB per file.

## Service bindings

`services: [{ "binding": "API", "service": "api" }]`, optionally with an
`entrypoint`. Fetch and RPC both work.

The target must be deployed to the same bucket, and every deploy makes its
project the fleet's app. Deploy the target first and the main app last, and
redeploy the main app after each target deploy. The target's own cron
triggers never run. In `celld dev`, see
[the gap in SKILL.md](../SKILL.md#run-locally).

## Dynamic Workers

`worker_loaders: [{ "binding": "LOADER" }]`. Loaded code runs in its own
isolate inside the node process, not in another process: it is not a
security boundary against hostile code. A node holds at most 256 live
Dynamic Workers. A loaded Worker gets no bindings or vars of its loader, only
the `env` its `WorkerCode` passes.
