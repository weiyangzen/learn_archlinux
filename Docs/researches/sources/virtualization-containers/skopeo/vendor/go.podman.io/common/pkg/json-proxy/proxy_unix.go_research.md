# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/json-proxy/proxy_unix.go

Source group: `group-037465-8af5a455d642`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/json-proxy/handler.go`
- **Purpose:** Core JSON-RPC method implementation for image operations (init, open/close image handles, manifest/config/blob/layer retrieval, pipe lifecycle, request dispatch).
- **Important symbols/config:**
  - `handler` holds DI hooks (`getSystemContext`, `getPolicyContext`), runtime state (`sysctx`, `policyctx`, `cache`, `images`, `activePipes`), and global `lock`.
  - `Initialize` is mandatory gate; sets `sysctx != nil` as “initialized” sentinel.
  - `openImageImpl(..., allowNotFound)` powers `OpenImage` and `OpenImageOptional` (`sentinelImageID=0` for optional-not-found).
  - `GetBlob` verifies byte count + digest; `GetRawBlob` skips verification and returns `fd + errfd`.
  - `FinishPipe` synchronizes async pipe writers via `activePipe.wg`.
  - `processRequest` method switch is protocol surface; comments warn protocol bump when adding methods.
- **Dependencies:** `containers/image` stack (`image`, `manifest`, `types`, `alltransports`, `blobinfocache`, `signature`), OCI image spec media types, digest verification, Go `os.Pipe`/goroutines, logrus.
- **Integration role:** Acts as server-side execution engine behind Unix socket manager; normalizes image data to OCI-centric outputs while preserving original digest identity.
- **Risks / edge cases:**
  - Coarse mutex around most operations can serialize long calls (network/blob reads initiated while lock held).
  - `imageSerial` overflow explicitly unhandled.
  - `CloseImage` ignores `src.Close()` error.
  - `GetLayerInfo` inline return may exceed transport limits (already documented as legacy risk).
  - `GetRawBlob` error path relies on JSON over `errfd`; clients must consume both FDs correctly.
- **Study notes:** Signature policy behavior is nuanced: for multi-arch, success of either top-level or selected instance signature is accepted; for single-manifest, top-level verification failure is fatal.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/json-proxy/proxy.go`
- **Purpose:** Option/config layer for constructing manager dependencies.
- **Important symbols/config:**
  - `options` contains function providers and logger.
  - `Option` functional options pattern.
  - `WithSystemContext`, `WithPolicyContext`, `WithLogger` configure required runtime hooks.
- **Dependencies:** logrus, `types.SystemContext`, `signature.PolicyContext`.
- **Integration role:** Decouples manager from concrete policy/system-context creation; enables embedding caller-specific auth/policy/transport settings.
- **Risks / edge cases:** No validation here; correctness deferred to `NewManager` in Unix file.
- **Study notes:** Experimental API marker indicates compatibility instability; callers should avoid hard-coding long-term contracts.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/json-proxy/proxy_unix.go`
- **Purpose:** Unix-only manager implementation that owns socket loop and delegates each packet to `handler.processRequest`.
- **Important symbols/config:**
  - `NewManager` validates required options (`WithSystemContext`, `WithPolicyContext`), sets default logger.
  - `Serve(ctx, sockfd)` converts inherited FD to `*net.UnixConn`, reads datagrams up to `maxMsgSize`, dispatches, writes reply (with ancillary FDs).
  - `Close` forwards cleanup to handler.
- **Dependencies:** Unix sockets (`net.FileConn`, `WriteMsgUnix` path via `replyBuf.send`), context cancellation, handler lifecycle.
- **Integration role:** Process boundary adapter: receives JSON requests on socket, returns JSON + SCM_RIGHTS FDs for streaming payloads.
- **Risks / edge cases:**
  - Assumes socket FD is Unix-domain and packet-oriented behavior matches protocol expectations.
  - `defer m.handler.close()` in `Serve` plus explicit `Close` can cause double-close-style warnings (mostly benign if idempotent enough).
- **Study notes:** EOF terminates serve loop cleanly; explicit `"Shutdown"` request also terminates via handler.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/json-proxy/types.go`
- **Purpose:** Shared protocol/state types and constants for request/reply wire contract and internal tracking.
- **Important symbols/config:**
  - `protocolVersion = "0.2.8"`; includes `reply.ErrorCode` support note.
  - Limits: `maxMsgSize=32KiB`, `maxJSONFloat=2^53-1` for JS-safe integer transport.
  - `request`, `reply`, `replyBuf`, `activePipe`, `openImage`, `convertedLayerInfo`.
  - Error taxonomy: `proxyErrPipe`, `proxyErrRetryable`, `proxyErrOther`; mapping via `mapProxyErrorCode`.
- **Dependencies:** retry classifier (`go.podman.io/common/pkg/retry`), syscall EPIPE, containers/image types.
- **Integration role:** Defines stable-ish cross-process contract consumed by both server and client; central place for protocol evolution.
- **Risks / edge cases:**
  - JSON number transport via float64 requires strict bounds checks (implemented, but caller misuse still possible).
  - Protocol changes require coordinated client updates; comments signal versioning discipline but no enforcement mechanism here.
- **Study notes:** `newProxyError` is used for out-of-band error channel (`GetRawBlob`), distinct from normal RPC error in `reply`.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/json-proxy/types_unix.go`
- **Purpose:** Unix-specific serialization/send path for replies, including SCM_RIGHTS FD passing.
- **Important symbols/config:**
  - `replyBuf.send(conn, err)` builds `reply{Success,Value,PipeID,ErrorCode,Error}` JSON.
  - Attaches `fd` and optional `errfd` in ancillary data (`syscall.UnixRights`).
  - Validates full data and OOB write (`io.ErrShortWrite` on partial).
- **Dependencies:** `net.UnixConn.WriteMsgUnix`, JSON marshalling, syscall ancillary data.
- **Integration role:** Critical boundary function enabling large payload streaming through passed pipe FDs while keeping control plane in JSON.
- **Risks / edge cases:**
  - Uses global `logrus.Debugf` instead of manager-injected logger (inconsistent logging control).
  - Assumes receiver correctly handles fd ordering (`data fd` first, optional `errfd` second).
- **Study notes:** Function closes owned FDs after send attempt, so ownership transfer semantics are “send then local close.”

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/json-proxy/utils.go`
- **Purpose:** Error classification helpers for “image not found” handling, especially for optional open flow.
- **Important symbols/config:**
  - `isNotFoundImageError(err)` aggregates multiple backend-specific not-found signals.
  - `isDockerManifestUnknownError(err)` checks Docker API error code `ManifestUnknown`.
- **Dependencies:** Docker distribution error coder API, containers/image storage + OCI layout/archive typed errors.
- **Integration role:** Lets `OpenImageOptional` convert heterogeneous backend miss-errors into wire-level sentinel (`image ID 0`) instead of hard failure.
- **Risks / edge cases:**
  - Coverage depends on known error types; new transports/backends may return miss-errors not recognized here.
- **Study notes:** This is protocol behavior-critical: overly broad matching could hide real failures, overly narrow matching breaks optional-open semantics.

