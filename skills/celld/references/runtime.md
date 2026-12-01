# Runtime differences

What breaks code ported from Cloudflare or another Workers runtime. The full
list is celld's
[Cloudflare compatibility](https://celld.dev/docs/cloudflare-compat/) page.

## Requests and responses

- **The Cache API always misses.** `caches.default.put()` stores nothing and
  `match()` returns `undefined`. Cache in KV, R2 or a Durable Object.
- **The `cache` option of `fetch` throws**: `The 'cache' field on
  'RequestInitializerDict' is not implemented.` Remove it.
- **celld sets `Content-Length` itself.** The Worker's header is dropped: a
  fixed body gets its real length, and a streamed body goes out chunked even
  when the Worker set a length. Only `HEAD` keeps the Worker's value. A
  client that needs a length (a download progress bar, a media player) must
  get a fixed body.
- **An idle stream dies after 60 seconds.** An unclaimed HTTP stream with no
  successful read or write for 60 seconds expires, and then reports an
  error, not EOF. Each operation restarts the 60 seconds, so a long-lived
  stream that can sit idle needs periodic writes.
- **`request.url` is `http://` plus the request's `Host`**, even behind a
  TLS proxy, unless the nodes trust the proxy's `X-Forwarded-Host` and
  `X-Forwarded-Proto` (`CELLD_TRUST_FORWARDED_HEADERS=1`). Prefer relative
  links to absolute URLs built from `request.url`.
- `request.cf` has no edge fields (geolocation, colo, TLS).
  `ctx.passThroughOnException()` does nothing.
- **An uncaught exception returns a 500 with the error and a stack frame in
  the body**, and nothing in the log. Catch, log and answer yourself.

## WebSockets

- **1012 on moves.** When a Durable Object changes node, its hibernatable
  WebSockets close with code 1012; when a deploy forces a busy object over,
  its regular WebSockets do. Clients must reconnect and resume.
- **1 MiB input budget.** Each socket's unread incoming frames share a 1 MiB
  budget; a message over 1 MiB takes all of it. Read promptly, and chunk
  large uploads.
- An outbound socket from a Worker closes when its event and `waitUntil`
  work end; from a Durable Object, when the object moves.
- `acceptWebSocket()` throws when the isolate is above 90% of its heap limit
  (128 MB by default).

## Time

- **Clocks advance only at I/O.** `Date.now()` and `performance.now()` are
  equal and stay fixed while JavaScript runs; `performance.timeOrigin` is
  `0`. You cannot time CPU work.

## Node.js

- **`nodejs_compat` is ignored**, like every compatibility flag except a few
  (`js_rpc`, `delete_all_deletes_alarm`, `fetcher_no_get_put_delete`,
  `sqlite_vec`, `websocket_standard_binary_type`, the static-assets
  navigation flags). The Node.js modules below load with or without it.
- **Partial Node.js.** Implemented: `assert`, `async_hooks`, `buffer`,
  `diagnostics_channel`, `events`, `fs`, `os`, `path`, `stream`,
  `timers/promises`, `util`, and parts of `crypto` and `zlib`. Importing any
  other built-in succeeds, and its first call throws.
- `process` has only the fields workerd defines. `process.listeners` and
  `process.kill` are undefined.
- `node:crypto` lacks Diffie-Hellman, ciphers, streaming signatures, RSA-PSS
  and DSA. `node:zlib` has only synchronous gzip and deflate.
- `node:fs` reads the bundle at `/bundle` and an empty, per-request `/tmp`.
- A raw ESM Worker has no global `require()`; the bundler supports a
  synchronous `require()` of a built-in.

## Web Crypto

- **ECDSA signs only with P-256 and SHA-256.** Generating a P-384 key
  succeeds; signing with it throws.
- **A secret key cannot be exported as `jwk`** (HMAC, AES).
- AES-GCM tags are 96-128 bits. RSA-OAEP takes SHA-1, SHA-256, SHA-384 or
  SHA-512.
- Ed25519 and X25519 work; their `raw` format is the 32-byte point.

## Missing handlers and APIs

- No `tail` or `email` handlers. Dynamic Workers have their own tail
  mechanism.
- `BroadcastChannel` exists but its constructor throws.
- A TCP socket (`connect()`) cannot outlive its event, and celld does not
  block the ports Cloudflare blocks.

## State

celld runs many requests in one isolate and retires isolates at any time.
Keep state in a binding, never in module scope.
