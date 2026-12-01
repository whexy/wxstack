---
name: celld
description: Build, run locally, deploy, debug and operate Cloudflare Workers-style apps on celld, a self-hosted runtime where a fleet of nodes serves one app from an object-storage bucket. Use when a task builds, ports, deploys or debugs a Worker on celld, or touches a celld fleet's data, deployments or nodes.
---

# celld

[celld](https://celld.dev/docs/) ([source](https://github.com/denoland/celld))
is one binary that runs a Cloudflare Workers app (Workers, Durable Objects,
KV, R2, D1, Queues, Workflows, Cron Triggers, static assets) from its
Wrangler config, on the user's machines. Nothing goes to Cloudflare: never
run `wrangler deploy`. This skill was checked against celld v0.6.3.

Three terms:

- A **node** is one `celld` process. It serves the Worker on a public
  listener, and talks to other nodes and operators on an internal one.
- A **fleet** is the nodes that share one bucket (S3-compatible, Google Cloud
  Storage or Azure Blob). The bucket holds the deployment and all durable
  state, so nodes are replaceable. **A fleet runs exactly one app.**
- A **cell** is a Durable Object instance. KV namespaces, D1 databases,
  queues and Workflow instances are cells too. One node owns a cell at a
  time, and ownership moves when nodes stop, start or rebalance.

There is no control plane, account or login. `celld deploy` bundles the
project, writes it to the bucket and moves the bucket's
`deploy/current.json` pointer; every node polls that pointer and adopts the
new version in place. Whoever holds the bucket credentials controls the
fleet: its code, every cell's data and its deploy-time vars.

## Reach the user's fleet

Every command except `celld dev` and `celld deploy --dry-run` needs the
fleet's bucket. Ask the user for whichever of these is missing:

| Value           | What it is                                                                                          |
| --------------- | --------------------------------------------------------------------------------------------------- |
| Bucket          | `s3://NAME[/PREFIX]`, `gs://NAME` or `az://NAME`; celld reads `CELLD_BUCKET`                         |
| Endpoint        | For an S3-compatible store other than AWS, its URL (`S3_ENDPOINT`), and the region (`AWS_REGION`)  |
| Credentials     | The bucket's keys, through the standard AWS, Google or Azure credential chain                       |
| App URL         | Where the fleet's public listener is reached                                                        |
| Internal access | Whether you can reach the nodes' internal listeners; `d1`, `kv`, `queue` and `diagnose` need them  |

Never ask for credentials in chat, print them, pass them as arguments, or
write them to a file or the project. The user puts them in the environment
of your commands. If your harness has a secret-entry tool, you may use it and
pass the values in the environment of the single command that needs them.

`celld deploy` makes its project the app of whatever bucket it is given.
Before the first deploy to a bucket, confirm with the user that it belongs to
this app.

## Get the CLI

Use the fleet's celld version: mixed versions cannot share a fleet, and the
CLI writes the format the nodes read. Download the release binary and verify
its build attestation:

```sh
gh release download v0.6.3 -R denoland/celld -p 'celld-x86_64-unknown-linux-gnu.gz' -D <dir>
gh attestation verify <dir>/celld-x86_64-unknown-linux-gnu.gz -R denoland/celld
gunzip <dir>/celld-x86_64-unknown-linux-gnu.gz
```

Releases also ship `aarch64-unknown-linux-gnu` and `aarch64-apple-darwin`.
`celld --version` prints the version.

`celld dev` and `celld deploy` bundle with `esbuild` from `PATH` (or
`CELLD_ESBUILD`). Make it a devDependency and run celld through npm scripts,
which put `node_modules/.bin` on `PATH`:

```sh
npm install -D esbuild
```

## Set up the project

celld reads `wrangler.jsonc` or `wrangler.json` and refuses `wrangler.toml`.
It accepts only these top-level keys; any other key, including `build`,
`routes`, `env`, `observability` and `account_id`, stops the deploy:

`$schema`, `name`, `main`, `no_bundle`, `compatibility_date`,
`compatibility_flags`, `durable_objects`, `migrations`, `assets`,
`services`, `triggers`, `vars`, `d1_databases`, `kv_namespaces`, `queues`,
`workflows`, `r2_buckets`, `worker_loaders`, `containers`, `define`, `rules`

- `name` is 1-63 lowercase letters, digits and inner hyphens. Durable Object
  ids derive from it, so renaming the Worker strands every object's data.
- Every `vars` value must be a string.
- There is no `env` key. Another fleet, such as staging, needs its own
  config file.
- A build step runs from npm scripts, before celld:

```json
"scripts": {
  "dev": "npm run build && celld dev",
  "deploy": "npm run build && celld deploy"
}
```

`celld deploy --dry-run` bundles and validates the config without a bucket;
run it after every config change. [references/bindings.md](references/bindings.md)
covers each binding's config and its differences from Cloudflare.
[references/runtime.md](references/runtime.md) lists the runtime
differences that break ported code; read it before porting a Worker.

## Run locally

```sh
celld dev
```

It runs one node on a local store in `.celld/dev` and serves the Worker at
`http://127.0.0.1:9876` (`--port`, `--host`). State survives restarts and is
not migrated when the config changes; `--clean` starts empty. It rebundles
on every change under the project but does not rerun your build;
`--no-watch` stops watching.

- Vars come from `.dev.vars`, or else `.env` then `.env.local`, and override
  `vars`. `celld deploy` never reads them. Add `.dev.vars`, `.env`,
  `.env.local` and `.celld/` to `.gitignore`.
- There is no `--var` flag; put values in `.dev.vars`.
- Worker `console` output, and the internal listener's address, appear only
  with `--logs`.

What `celld dev` cannot do:

- Apply D1 migrations, and `celld d1`, `kv`, `r2` and `queue` cannot reach
  its store. Test those on a throwaway local fleet
  ([references/data.md](references/data.md#a-throwaway-local-fleet)).
- Trigger a cron handler. Set the schedule to `* * * * *` while you test.
- Start with a service binding whose target is not in its store. Put the
  target's config in the same directory, run `celld dev <target-config>`
  once and stop it, then run `celld dev`; both share `.celld/dev`.
- Move cells between nodes, so it never shows WebSocket 1012 closes or
  version overlap. To test a client's 1012 handling, put a small proxy
  between it and `celld dev` that closes with 1012.
- Deploy in place on a file change: that restarts its node, which closes
  every socket with 1006 (`NodeFenced` in the log), as stopping it does. To
  test an in-place deploy, run `celld dev --no-watch --logs` and
  `curl -X POST http://<internal address>/reload`, which adopts the
  deployment again with sockets open.

## Deploy and verify

```sh
npm run deploy
```

The deploy prints the version id; nodes adopt it within 30 seconds
(`CELLD_DEPLOY_POLL_S`) without a restart. A version that does not build on
a node leaves the old one serving, and the error is in the node log.

During adoption, a request on one version can call a Durable Object already
on the other, so two adjacent versions must accept each other's calls. An
idle object moves at its next activation; after 60 seconds celld forces a
busy one over, cancelling its work and closing its regular WebSockets with
code 1012.

Then check:

- `GET /.well-known/celld/health` on the app URL is `{"ok":true}`. celld
  reserves only this path; the Worker owns every other, including `/health`.
- Request the app and check the responses.
- `celld cell list` lists the Durable Objects that have received an event.
- If you can reach internal listeners, `celld diagnose` shows each node's
  lease, reachability and load.

There is no `tail`. Worker `console` output goes to each node's log as
`cell_console` lines at `INFO`; a node whose `RUST_LOG` filter drops that
level drops them (`RUST_LOG=warn,cell_console=info` keeps them). An uncaught
exception is not logged: the client gets a 500 whose body carries the error
and a stack frame. Catch errors in the handler, log them with
`console.error`, and return your own response.
[references/troubleshooting.md](references/troubleshooting.md) maps symptoms
to causes.

## Secrets

celld has no secret store. A value that must stay out of Git becomes a
`vars` entry at deploy time. It reaches you the way credentials do, never
through chat:

1. Write a copy of the config with the value merged into `vars`, as JSON, in
   the same directory as the project's config. celld resolves `main`,
   `assets` and migrations from the config's directory.
2. `celld deploy <that file>`, then delete it.

The value is stored in plaintext in the deployment's `manifest.json` in the
bucket, readable by anyone with the bucket credentials. Every later deploy
must pass it again, or the new version has no such var. Never commit the
merged config, `.dev.vars` or `.env`.

## Outbound network

celld does not filter Worker egress; the fleet's network does, and an
operator may allow none. A `fetch` the network refuses fails, and that is
not a bug in the Worker. Tell the user what has to reach where; do not
route around the fence.

## Next.js

Not supported. A default `@opennextjs/cloudflare` build (Next.js 16.4,
adapter 1.20) fails on celld v0.6.3. With `images` removed from its
`wrangler.jsonc`, which celld rejects, it deploys and serves static files,
but every server-rendered route returns 500:

```
Worker failed: rejected: TypeError: process.listeners is not a function [at
installUnhandledRejectionFilter (worker.js:1783:138) <- at .open-next/server-functions/default/node_modules/next/dist/server/node-environment-extensions/unhandled-rejection.external.js
(worker.js:1912:28) <- at worker.js:868:58]
```

Next's server calls `process.listeners` when it loads, and celld's `process`
lacks it ([references/runtime.md](references/runtime.md#nodejs)). Tell the
user; do not patch Next or celld to get past it.

## Remove things

celld has no command that deletes a deployment, a cell or a fleet. Removing
an app means stopping its nodes and deleting or emptying its bucket, which is
the user's decision.

Data commands delete for good: `celld kv delete`, `celld r2 delete`,
`celld queue purge`, and SQL through `celld d1 execute`. Show the user what
would go and get their go-ahead first. Never write, overwrite or delete
celld's own objects in the bucket (`cells/`, `deploy/`, `deploy-blobs/`,
`fleet/`, `nodes/`, `wake/` and the rest) with another S3 tool: a cell can
restart empty.

## Operate a fleet

Starting nodes, scaling, rollouts and upgrades are in
[references/operate.md](references/operate.md). celld does not scale itself,
and some upgrades need every node stopped first.
