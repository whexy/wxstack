# Troubleshooting

| Symptom                                                                    | Cause and fix                                                                                         |
| -------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Deploy: `does not support these config keys: build`                        | Remove the key; run the build from npm scripts before celld. Same for `routes`, `env` and the rest    |
| Deploy: `wrangler.toml is not supported`                                   | Convert it to `wrangler.jsonc`                                                                        |
| Deploy: `var binding N must be a string`                                   | Quote the value in `vars`                                                                             |
| `Error: esbuild not found (esbuild)`                                       | Add `esbuild` as a devDependency and run celld through `npm run`, or set `CELLD_ESBUILD`              |
| `celld dev`: `load service binding target <name>` ... `no such key`        | The target is not in the local store; see "What `celld dev` cannot do" in SKILL.md                    |
| `celld kv`/`d1`/`queue`: `enumerate node leases` after transport timeouts  | No bucket at the given address: these never reach `celld dev`. Use a fleet or a throwaway fleet       |
| `celld kv`/`d1`/`queue` hang or fail reaching a node                       | The nodes' internal listeners are not reachable from this machine                                     |
| 500 with body `Worker failed: rejected: <error> [at ...]`                  | The handler threw; the body holds the error. It is not in the node log                                |
| 500, `The 'cache' field on 'RequestInitializerDict' is not implemented.`   | Remove `cache` from the `fetch` options                                                               |
| `TypeError: <x> is not a function` from a Node.js API                      | Partial Node.js; see runtime.md. A dependency that needs it does not run on celld                     |
| `ECDSA P-256 supports only SHA-256` or `ECDSA signatures support only P-256` | Web Crypto limits; sign with P-256 and SHA-256, or Ed25519                                          |
| `unsupported key export`                                                   | A secret key cannot be exported as `jwk`; use `raw`                                                   |
| 503 with `X-Celld-Overload: cell`                                          | Over 64 concurrent requests to one Durable Object; retry after `Retry-After`, or shard the object     |
| WebSocket clients drop with 1012                                           | The object moved node or a deploy forced it over; reconnect and resume                                |
| `WebSocket close code 1008 is not permitted`                               | `close()` takes only 1000 and 3000-4999; use a 4xxx code                                              |
| `deserializeAttachment()` is `undefined` after a deploy; the socket stays open | The attachment was set before `acceptWebSocket()` ([celld#329](https://github.com/denoland/celld/issues/329)); set it after |
| `celld dev`: every WebSocket closes with 1006, log shows `NodeFenced`     | A file change restarted the node; that is not a deploy. See "What `celld dev` cannot do" in SKILL.md  |
| Per-socket state left over after a node roll                               | `webSocketClose` does not run when the object moves; clean up on a later event                        |
| A D1 query fails with `no such table` in `celld dev`                       | `celld dev` applies no migrations; test them on a throwaway fleet                                     |
| A D1 read returns nothing and no error                                     | A misspelled `database_name` or `database_id` opens a new, empty database                             |
| Durable Objects lost their data after a deploy                             | The Worker `name` or the class name changed, so the ids changed. Restore the old name                 |
| Old code still serving after a deploy                                      | Nodes poll every 30 s; a version that fails to build on a node leaves the old one, with the error in the node log |
| No `console` output anywhere                                               | `celld dev` needs `--logs`; a node's `RUST_LOG` must keep `cell_console` at `INFO`                     |
