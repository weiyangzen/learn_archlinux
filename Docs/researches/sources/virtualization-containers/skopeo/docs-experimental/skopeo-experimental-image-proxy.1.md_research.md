# Research: sources/virtualization-containers/skopeo/docs-experimental/skopeo-experimental-image-proxy.1.md

Source group: `group-037210-b07519c808ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/docs-experimental/skopeo-experimental-image-proxy.1.md`

**Purpose**
- Man page for `skopeo experimental-image-proxy`, an experimental API server exposing image-fetch operations over a JSON + FD-passing protocol.
- Targets clients that need container-image access for non-native storage backends (example given: bootc/ostree workflows).

**Important Symbols / Configuration**
- Entry command: `skopeo experimental-image-proxy [options]`.
- Transport socket: `SOCK_SEQPACKET socketpair(2)`; server expects socket FD on `stdin` by default, overridable via `--sockfd`.
- Protocol envelope:
  - Request: `{ "method": "...", "args": [...] }`
  - Reply: `{ "success", "value", "pipeid", "error_code", "error" }`
- Current protocol version: `0.2.8`.
- Core methods: `Initialize`, `OpenImage`, `OpenImageOptional`, `CloseImage`, `GetManifest`, `GetFullConfig`, `GetBlob`, `GetRawBlob`, `GetLayerInfoPiped`, `FinishPipe`, `Shutdown`.
- Deprecated methods: `GetConfig`, `GetLayerInfo`.
- Registry/auth-related options inherited from skopeo (`--authfile`, `--creds`, `--tls-verify`, `--cert-dir`, etc.).

**Dependencies**
- Runtime primitives: `socketpair(2)`, `pipe(2)`, Unix FD passing (not supported on Windows).
- Container ecosystem dependencies implied: registry auth config (`containers-auth.json`), skopeo credential and transport stack.
- Reference client dependency surface: Rust client library `containers-image-proxy-rs`.

**Integration Role**
- Defines the contract between skopeo proxy server and external consumers (custom runtimes, image-processing tools).
- Separates metadata/control (JSON packets) from large payload streams (pipes), avoiding large message limits.
- `FinishPipe` provides lifecycle/error finalization for streamed objects; `GetRawBlob` uses a different dual-FD completion/error model.

**Risks / Sharp Edges**
- Experimental status: API and behavior may change; hidden command, unstable compatibility expectations.
- Correctness dependency on client discipline: clients must call `Initialize` first, `FinishPipe` for piped methods, and handle shutdown/resource cleanup.
- Streaming error semantics are non-trivial (`error_code`, `FinishPipe`, dedicated error pipe for `GetRawBlob`).
- Potential naming inconsistency in docs: `ProxyError` section says `GetBlobRaw` while method list uses `GetRawBlob`.
- Deprecated method behavior can cause partial/oversized responses (`GetConfig` incomplete config, `GetLayerInfo` message-size risk).

**Study Notes**
- Learn method sequencing as a state machine: `Initialize` -> open/use image -> finish each pipe -> close image -> `Shutdown`.
- Compare `GetBlob` vs `GetRawBlob` operationally (verification, error channel, completion handshake).
- Track protocol-history changes (`0.2.1` to `0.2.8`) when auditing client/server compatibility.
- For implementation review, focus on FD lifecycle, backpressure, and error propagation boundaries.

