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

- **1012 on moves.** When a Durable Object changes node (a node roll or a
  rebalance), its hibernatable WebSockets close with 1012, some with 1006;
  when a deploy forces a busy object over, its regular WebSockets do.
  Clients must reconnect and resume. A long-lived client also needs an
  application-level heartbeat with a timeout, for a network path that dies
  without delivering a close.
- **No close handler on a move.** The object's storage moves to the new
  node but its sockets do not, and `webSocketClose` never runs for them.
  Clean up per-socket state in storage on a later event, such as each alarm
  or each new registration, not only in `webSocketClose`.
- **Call `serializeAttachment()` after `acceptWebSocket()`.** An in-place
  deploy keeps hibernatable WebSockets open with their tags and
  attachments, except that in v0.6.3 an attachment set before
  `acceptWebSocket()` is lost when a node adopts the new deployment
  ([denoland/celld#329](https://github.com/denoland/celld/issues/329)).
  `deserializeAttachment()` then returns `undefined`, the socket stays open,
  and nothing is logged. Cloudflare keeps the attachment in either order. An
  object that finds a socket's role or id in its attachment then drops that
  socket's messages without a close.
- **`close(code)` accepts only 1000 and 3000-4999.** Any other code, such as
  1008, throws `WebSocket close code 1008 is not permitted`, and a swallowed
  throw leaves the socket open. Use a 4xxx code.
- **1 MiB input budget.** Each socket's unread incoming frames share a 1 MiB
  budget, and a message over 1 MiB takes all of it. Large messages still
  cross: one just under 64 MiB was measured.
- A hibernatable WebSocket is not an HTTP stream: one idle for 100 seconds
  was measured to survive the 60-second expiry.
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
