# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/container/container.go

Source group: `group-033589-fe32e0e103db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/container/container.go`

- **Purpose**
  - Implements BuildKit gateway-side container lifecycle: mount preparation, process start/exec, secret env injection, file/dir/stat reads from mounted filesystems, and cleanup/release.
  - Bridges protobuf mount specs (`opspb.Mount`) and worker refs into executor-ready mounts.

- **Important symbols / configuration**
  - `NewContainerRequest`, `Mount`: input contract for creating a gateway container.
  - `NewContainer(...)`: builds `gatewayContainer`, resolves platform defaults, prepares mounts, wires cleanup in LIFO order.
  - `PrepareMounts(...)`: core mount planner for `BIND`, `CACHE`, `TMPFS`, `SECRET`, `SSH`, output refs, and root mount handling.
  - `gatewayContainer.Start(...)`: first call uses `executor.Run`, later calls use `executor.Exec`; sets default `PATH` and optional `TERM`.
  - `loadSecretEnv(...)`: fetches secrets via session and injects env pairs.
  - `Release(...)`: cancels context, waits process errgroup, then executes cleanup callbacks.
  - FS inspection APIs: `ReadFile`, `ReadDir`, `StatFile`, lazy `mount(...)`.
  - Utilities: `MountWithSession`, `mkstat`, `relpath`, `addDefaultEnvvar`.

- **Dependencies**
  - BuildKit internals: `cache`, `executor`, `session`, `mounts`, `snapshot`, `worker`, `opspb`.
  - Concurrency/context: `errgroup`, cancel-cause context, mutexes.
  - Filesystem APIs: `io/fs`, `os.OpenRoot`, `fs.ReadLink/ReadDir/Stat/Lstat`.
  - Platform/path behavior via `runtime` and `util/system`.

- **Integration role**
  - Sits between gateway frontend clients and worker executor/cache backends.
  - Converts abstract mount graph + session semantics into runnable container processes and inspectable mounted filesystems.

- **Risks / edge cases**
  - Root mount mutability logic is subtle: comment says root needs mutable ref “even if no output,” but condition currently gates on `ReadonlyRootFS`; worth validating intended behavior for writable root without output.
  - Secret env optional-missing case still appends `NAME=` (empty value), which may be surprising.
  - `isPathEscapesRootError` matching depends on error text substring; brittle across platform/runtime changes.
  - `mount(...)` caches mounted FS and cleanup callbacks; correctness depends on `Release` always being called.
  - Sort-by-destination mount ordering may hide overlap/shadowing issues if callers provide conflicting destinations.

- **Study notes**
  - Trace lifecycle in order: `NewContainer` -> `PrepareMounts` -> `Start`/`Exec` -> `Read*`/`Stat*` -> `Release`.
  - Review `CACHE` vs `BIND` output semantics and `NoCommit` behavior for cache mounts.
  - Verify root mount behavior against upstream BuildKit tests or historical commits before changing.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/container/util.go`

- **Purpose**
  - Small helpers for parsing extra host mappings and detecting “path escapes root” stat errors.

- **Important symbols / configuration**
  - `ParseExtraHosts(...)`: converts protobuf `HostIP` entries to `executor.HostIP`, validates IPs with `net.ParseIP`.
  - `isPathEscapesRootError(...)`: checks `*os.PathError` and string-matches `"path escapes"`.

- **Dependencies**
  - `net`, `os`, `strings`, BuildKit `executor` and `pb`, `pkg/errors`.

- **Integration role**
  - `ParseExtraHosts` feeds container start metadata (`ExtraHosts`).
  - `isPathEscapesRootError` is used by `StatFile` fallback logic in `container.go` (stat -> lstat when symlink resolution crosses root boundary).

- **Risks / edge cases**
  - Error-text matching is locale/runtime-message dependent and may miss equivalent errors with different wording.
  - `ParseExtraHosts` fails fast on first invalid IP; no partial acceptance.

- **Study notes**
  - Keep this file aligned with any upstream changes in Go’s path escape error messages.
  - If robustness is needed, prefer typed/sentinel errors over substring matching where available.

