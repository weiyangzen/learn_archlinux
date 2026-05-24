# Research: sources/virtualization-containers/podman/pkg/autoupdate/autoupdate.go

Source group: `group-034676-f68ef33728fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/pkg/autoupdate/autoupdate.go`

### Purpose
Implements Podman’s container auto-update orchestration for non-remote Linux/FreeBSD builds. It discovers eligible running containers, checks update availability (`registry` or `local` policy), applies updates, restarts owning systemd units, and optionally rolls back on restart failure.

### Important symbols and configuration
- `type Policy string` with:
  - `PolicyDefault = "disabled"`
  - `PolicyRegistryImage = "registry"`
  - `PolicyLocalImage = "local"`
- `supportedPolicies`:
  - Accepts `""`, `disabled`, deprecated `image` (mapped to `registry`), `registry`, `local`.
- `LookupPolicy(s)`:
  - Validates label policy and returns deterministic error text via sorted keys.
- `updater`:
  - Holds DBus connection, CLI/options (`entities.AutoUpdateOptions`), runtime handle, per-unit task map, and dedupe map `updatedRawImages`.
- `task`:
  - Per-container update state: authfile, policy, current image, raw image name, systemd unit, status.
- Status constants:
  - `"failed"`, `"true"`, `"false"`, `"pending"`, `"rolled back"` for report output.
- Label-based config use:
  - `define.AutoUpdateLabel` (policy)
  - `define.AutoUpdateAuthfileLabel` (per-container auth override)
  - `systemdDefine.EnvVariable` (systemd unit label)

### Dependencies
- Systemd/DBus: `github.com/coreos/go-systemd/v22/dbus`, `pkg/systemd.ConnectToDBUS`, `RestartUnitContext`.
- Container/image runtime: `libpod.Runtime`, `libimage` APIs (`ListImages`, `LookupImage`, `Pull`, digest compare).
- Registry reference parsing: `go.podman.io/image/v5/docker.ParseReference`.
- Podman domain types/events:
  - `entities.AutoUpdateOptions`, `entities.AutoUpdateReport`
  - `events.AutoUpdate`
  - container state/error constants in `define`.
- Logging: `logrus`.

### Integration role
- Entry point: `AutoUpdate(ctx, runtime, options)`.
- Flow:
  1. `assembleTasks` builds `unit -> []*task` for running containers with update labels.
  2. DBus connection established once.
  3. For each systemd unit: check/update each task, then restart unit once if any task changed.
  4. On restart failure + `options.Rollback`, retag old images and restart again.
  5. Emit per-container reports (`task.report`) and aggregated non-fatal errors.
- Pod-aware restart behavior:
  - `systemdUnitForContainer` uses pod infra container’s unit when container belongs to a pod, so update triggers pod-level restart.

### Risks and edge cases
- Restart wait behavior:
  - `restartSystemdUnit` blocks on `result := <-restartChan`; relies on DBus/systemd delivering a terminal string.
- Rollback semantics:
  - Rollback is tag-based (`image.Tag(rawImageName)`), not full transactional restore; correctness depends on tag behavior and image retention.
- Dedupe map semantics:
  - `updatedRawImages` keyed by raw image name avoids repeated pulls but assumes name identity is appropriate across tasks.
- Scope limitation:
  - Only running containers are considered; stopped containers are skipped.
- Label/config fragility:
  - Missing/invalid labels produce per-container errors but continue processing (intended partial-failure behavior).
- Local policy behavior:
  - `local` policy only checks local image ID drift and does no pull; depends on external local image refresh process.
- Authfile precedence:
  - Container label overrides CLI/env `options.Authfile`, which may surprise operators expecting global authfile enforcement.

### Study notes
- Build tag `!remote && (linux || freebsd)` indicates daemon-side/system integration path only.
- Function boundaries are clean for tracing:
  - Discovery: `assembleImageMap`, `assembleTasks`
  - Decision: `updateAvailable` variants
  - Mutation: `registryUpdate`, `rollbackImage`
  - Service control: `restartSystemdUnit`
- Report `Updated` field is status-string based (`true/false/pending/failed/rolled back`), not boolean; downstream consumers must handle all states.

