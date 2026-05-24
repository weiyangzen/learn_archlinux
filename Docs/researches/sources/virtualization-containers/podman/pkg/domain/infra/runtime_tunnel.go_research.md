# Research: sources/virtualization-containers/podman/pkg/domain/infra/runtime_tunnel.go

Source group: `group-034704-2bf5c7b26ae2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/pkg/domain/infra/runtime.go`

- **Purpose**: Defines `newConnectionWithoutLock`, a low-level helper to create a Podman API client context from `entities.PodmanConfig`.
- **Important symbols/config**:
  - `newConnectionWithoutLock(ctx, facts)` calls `bindings.NewConnectionWithOptions`.
  - Passes connection/auth settings: `URI`, `Identity`, `TLSCertFile`, `TLSKeyFile`, `TLSCAFile`, `MachineMode`.
- **Dependencies**:
  - `go.podman.io/podman/v6/pkg/bindings` for remote connection creation.
  - `entities.PodmanConfig` as the source of runtime connection config.
- **Integration role**:
  - Shared by tunnel/runtime selectors (`runtime_tunnel.go`, ABI+tunnel mixed paths) as the canonical connection constructor.
- **Risks**:
  - No internal synchronization or caching here (by design); callers must enforce locking/reuse policy.
  - Failures surface directly from binding setup (TLS/URI/auth errors).
- **Study notes**:
  - Naming is intentional: lock behavior is delegated to callers; compare with `newConnection()` wrapper in `runtime_tunnel.go`.

---

### FILE: `sources/virtualization-containers/podman/pkg/domain/infra/runtime_abi.go`

- **Purpose**: Platform-specific (`!remote && (linux || freebsd)`) engine factory routing for container/image operations.
- **Important symbols/config**:
  - `NewContainerEngine(facts)`:
    - `ABIMode` -> `NewLibpodRuntime(...)`
    - `TunnelMode` -> direct tunnel engine with `newConnectionWithoutLock`.
  - `NewImageEngine(facts)`:
    - `ABIMode` -> `NewLibpodImageRuntime(...)`
    - `TunnelMode` -> tunnel image engine with `FarmNodeName`.
  - Unsupported modes return formatted errors.
- **Dependencies**:
  - Local runtime constructors (`NewLibpodRuntime`, `NewLibpodImageRuntime`).
  - Tunnel engines in `pkg/domain/infra/tunnel`.
- **Integration role**:
  - Main mode switch deciding local libpod ABI vs remote tunnel implementation on Linux/FreeBSD non-remote builds.
- **Risks**:
  - Tunnel path for container engine does not wrap URI in error text, while image engine does (`TODO: look at me!` suggests inconsistency).
  - Uses unlocked connection creation here; connection reuse semantics differ from `runtime_tunnel.go`.
- **Study notes**:
  - This file is the core “factory seam” where `EngineMode` policy is encoded.

---

### FILE: `sources/virtualization-containers/podman/pkg/domain/infra/runtime_libpod.go`

- **Purpose**: Builds/configures libpod runtime, caches shared runtime instance, and parses user namespace ID mappings.
- **Important symbols/config**:
  - Global singleton cache:
    - `runtimeSync sync.Once`, `runtimeLib`, `runtimeErr`.
    - `GetRuntime(...)` initializes once via `getRuntime(...)`.
  - `engineOpts`: internal toggles (`withFDS`, `reset`, `renumber`, `noBoltError`, `config`).
  - `getRuntime(...)`:
    - Collects `libpod.RuntimeOption` from CLI flags and `PodmanConfig`.
    - Handles storage config (`root`, `runroot`, `imagestore`, `storage-driver`, `storage-opts`, `pull-option`).
    - Applies runtime-level options (`runtime`, `conmon`, `tmpdir`, `events-backend`, `volumepath`, `cgroup-manager`, network/hooks/registries).
    - Loads TLS baseline via `tlsdetails.BaseTLSFromOptionalFile`.
    - Adds CDI dirs, syslog, static dir, SD notify.
  - `ParseIDMapping(...)`:
    - Supports auto userns, subuid/subgid fallback symmetry, uid/gid fallback symmetry.
    - Rootless fallback map (`0:<uid/gid>:1`) when needed.
    - Merges parent available maps + parsed explicit mappings.
- **Dependencies**:
  - `libpod`, `types.StoreOptions`, `idtools`, `rootless`, `namespaces`, `util`, `tlsdetails`, `pflag`.
- **Integration role**:
  - Central ABI runtime bootstrap for both container and image engines (`runtime_proxy.go`).
  - Encodes CLI-to-runtime translation logic for most infra-level behavior.
- **Risks**:
  - `sync.Once` singleton means first call freezes runtime config for process lifetime; later differing flags/config won’t reinitialize.
  - Extensive flag-driven branching; missing/incorrect flag wiring can silently change runtime behavior.
  - ID mapping behavior depends on host/kernel files (`/proc` mapping availability), producing environment-sensitive outcomes.
  - `pull-option` strict `key=value` parsing returns hard error on malformed entries.
- **Study notes**:
  - High-value file for debugging “CLI flag had no effect” and rootless mapping/storage issues.
  - Build-tag limited to local non-remote Linux/FreeBSD execution path.

---

### FILE: `sources/virtualization-containers/podman/pkg/domain/infra/runtime_proxy.go`

- **Purpose**: Thin adapter from shared libpod runtime to ABI engine structs.
- **Important symbols/config**:
  - `NewLibpodRuntime(...)` -> `GetRuntime(...)` -> `&abi.ContainerEngine{Libpod: r}`.
  - `NewLibpodImageRuntime(...)` -> `GetRuntime(...)` -> `&abi.ImageEngine{Libpod: r}`.
- **Dependencies**:
  - `abi` package engine implementations.
  - `GetRuntime` from `runtime_libpod.go`.
- **Integration role**:
  - Proxy boundary between infra factory code and ABI engine implementations.
  - Comment indicates planned EOL after repo separation.
- **Risks**:
  - Inherits singleton-runtime coupling from `GetRuntime`.
  - Minimal logic; failures are mostly upstream runtime init failures.
- **Study notes**:
  - Good entry point when tracing ABI engine construction call flow.

---

### FILE: `sources/virtualization-containers/podman/pkg/domain/infra/runtime_tunnel.go`

- **Purpose**: Remote/non-Linux-FreeBSD build path for tunnel-based engine creation with connection caching.
- **Important symbols/config**:
  - Build tag: `remote || !(linux || freebsd)`.
  - Global state:
    - `connectionMutex`
    - `connection *context.Context` cache.
  - `newConnection(facts, farmNodeName)`:
    - Locked creation/reuse.
    - Recreates connection when cache empty or `farmNodeName != ""`.
  - `NewContainerEngine`:
    - Rejects `ABIMode`, allows `TunnelMode`.
  - `NewImageEngine`:
    - Rejects `ABIMode`, allows `TunnelMode`, passes `FarmNodeName`.
- **Dependencies**:
  - Reuses `newConnectionWithoutLock`.
  - Tunnel engines from `pkg/domain/infra/tunnel`.
- **Integration role**:
  - Enforces remote-only behavior on unsupported direct-runtime platforms/builds.
  - Provides shared connection reuse policy for tunnel mode.
- **Risks**:
  - Global cached `*context.Context` can retain stale connection/session assumptions across calls.
  - `farmNodeName != ""` forces reconnect; behavior is implicit and easy to miss when debugging build-farm routing.
  - Global mutex/cache can complicate tests and parallel execution expectations.
- **Study notes**:
  - Key difference vs `runtime_abi.go`: here connection lifecycle is explicitly synchronized and cached.

