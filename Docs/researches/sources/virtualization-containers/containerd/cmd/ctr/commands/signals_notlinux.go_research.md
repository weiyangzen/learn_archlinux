# Research: sources/virtualization-containers/containerd/cmd/ctr/commands/signals_notlinux.go

Source group: `group-028326-f4507daa1c7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/cmd/ctr/commands/client.go`
- **Purpose**: Centralizes `ctr` command context/client setup: namespace scoping, command timeout/cancel behavior, daemon connect timeout, and startup deprecation checks.
- **Important symbols/config**
  - `AppContext(*cli.Context)`: wraps CLI context with `namespaces.WithNamespace`, timeout handling, and optional `SOURCE_DATE_EPOCH` injection.
  - `NewClient(*cli.Context, ...containerd.Opt)`: validates socket path, builds `containerd.Client`, returns `(client, ctx, cancel)`.
  - Env/config:
    - CLI flags: `timeout`, `connect-timeout`, `namespace`, `address`
    - Env: `SOURCE_DATE_EPOCH`, `CONTAINERD_SUPPRESS_DEPRECATION_WARNINGS`
- **Dependencies**
  - `containerd/v2/client`, `pkg/namespaces`, `pkg/epoch`, `urfave/cli/v2`, `containerd/log`, stdlib `os/strconv/context`.
- **Integration role**
  - Shared entry point used by command handlers to get a correctly-scoped context and connected client with consistent behavior.
- **Risks**
  - Deprecation introspection runs on startup unless suppressed; failures are only warnings, so stale/deprecated usage may continue unnoticed.
  - Socket accessibility check (`os.Stat`) can fail on transient/mount edge cases before actual dial attempt.
- **Study notes**
  - Returning `cancel` enforces explicit lifecycle management by callers.
  - `SOURCE_DATE_EPOCH` support suggests reproducibility concerns propagate through command execution context.

---

### `sources/virtualization-containers/containerd/cmd/ctr/commands/cni.go`
- **Purpose**: Defines minimal CNI-related metadata plumbing and namespaced container ID helper.
- **Important symbols/config**
  - `NetworkMetaData{ EnableCni bool }`
  - `CtrCniMetadataExtension = "ctr.cni-containerd.metadata"`
  - `init()`: `typeurl.Register(&NetworkMetaData{}, ".../commands", "NetworkMetaData")`
  - `FullID(ctx, container)`: returns `<namespace>-<id>` when namespace exists.
- **Dependencies**
  - `containerd/v2/client` container interface, `pkg/namespaces`, `containerd/typeurl/v2`.
- **Integration role**
  - Enables typed extension metadata transfer for container create flows when `ctr` CNI mode is used.
  - `FullID` provides stable namespaced identity formatting for places that need cross-namespace uniqueness.
- **Risks**
  - `FullID` string format is convention-based; collisions/ambiguity are possible if IDs/namespaces include unexpected separators.
- **Study notes**
  - TypeURL registration in `init` is global side effect; useful to trace when debugging extension decode failures.

---

### `sources/virtualization-containers/containerd/cmd/ctr/commands/commands.go`
- **Purpose**: Defines shared CLI flags and small utility helpers for label/annotation parsing, JSON output, and PID file writing.
- **Important symbols/config**
  - Global flag sets: `SnapshotterFlags`, `SnapshotterLabels`, `LabelFlag`, `RegistryFlags`, `RuntimeFlags`, `ContainerFlags`.
  - Parsers:
    - `ObjectWithLabelArgs`
    - `LabelArgs` (`key` without `=value` becomes `"true"`)
    - `AnnotationArgs` (strict `key=value`, errors otherwise)
  - Utilities:
    - `PrintAsJSON(any)` with `json.MarshalIndent`
    - `WritePidFile(path, pid)` via `atomicfile.New`
- **Dependencies**
  - `urfave/cli/v2`, containerd `defaults` + `pkg/atomicfile`, stdlib `json/path/filepath/strings/os/fmt`.
- **Integration role**
  - Acts as the common command-surface contract for many `ctr` subcommands; downstream command files compose these flag groups.
- **Risks**
  - `LabelArgs` silently accepts malformed label without `=` as boolean true; can hide user typos.
  - `PrintAsJSON` logs marshal error but still prints empty/partial state pattern depends on `b`.
- **Study notes**
  - `RuntimeFlags`/`ContainerFlags` are mutable globals extended by OS-specific files via `init()`; inspect build-target files for final flag set.

---

### `sources/virtualization-containers/containerd/cmd/ctr/commands/commands_unix.go`
- **Purpose**: Unix-only augmentation of runtime/container flags and runtime-option resolution logic.
- **Important symbols/config**
  - Build tag: `//go:build !windows`
  - `init()` appends:
    - Runtime: `runc-binary`, `runc-root`, `runc-systemd-cgroup`
    - Container: `rootfs`, `no-pivot`, `cpu-quota`, `cpu-period`, `rootfs-propagation`, `device`
  - `getRuncOptions`: builds `runc/options.Options`; validates `--runc-systemd-cgroup` requires `--cgroup`.
  - `RuntimeOptions`: enforces runc-only flags with runtime `io.containerd.runc.v2`; otherwise supports generic `runtime-config-path` via `runtimeoptions.Options`.
- **Dependencies**
  - `api/types/runc/options`, `api/types/runtimeoptions/v1`, `urfave/cli/v2`.
- **Integration role**
  - Converts user-facing CLI flags into typed runtime options passed into container/task creation flows.
- **Risks**
  - Validation only checks runtime string equality; custom aliases/wrappers around runc runtime name are not accepted.
- **Study notes**
  - Error messages are explicit and user-facing; useful to map CLI failure paths during troubleshooting.

---

### `sources/virtualization-containers/containerd/cmd/ctr/commands/commands_windows.go`
- **Purpose**: Windows-specific container flag augmentation; runtime options currently no-op.
- **Important symbols/config**
  - Adds container flags: `cpu-count`, `cpu-shares`, `cpu-max`, `device` (Windows class/device identifiers).
  - `RuntimeOptions` returns `nil, nil`.
- **Dependencies**
  - `urfave/cli/v2`.
- **Integration role**
  - Keeps cross-platform flag surface coherent while exposing Windows resource/device semantics.
- **Risks**
  - No runtime-option materialization here means downstream runtime-specific behavior must come from other layers.
- **Study notes**
  - Compare with Unix file to understand platform divergence in resource control knobs.

---

### `sources/virtualization-containers/containerd/cmd/ctr/commands/resolver.go`
- **Purpose**: Builds registry resolver and static credential helper from CLI/env inputs, including TLS and HTTP debug behaviors.
- **Important symbols/config**
  - `PushTracker = docker.NewInMemoryTracker()`
  - `GetResolver(ctx, cliCtx)`:
    - Parses `--user` (`user[:pass]`) or `--refresh`
    - Prompts password if needed (`passwordPrompt`)
    - Configures host behavior: `plain-http`, `hosts-dir`, TLS, `http-dump`
    - Returns `docker.NewResolver`
  - `resolverDefaultTLS`:
    - `--skip-verify`, `--tlscacert`, `--tlscert` + `--tlskey` pair validation
    - returns `nil` when no TLS overrides
  - Static transfer creds:
    - `NewStaticCredentials(...)`
    - `staticCredentials.GetCredentials(...)` only for exact `ref` match.
- **Dependencies**
  - `core/remotes`, `docker` resolver/config, `core/transfer/registry`, `httpdbg`, `containerd/console`, stdlib TLS/x509/http/io.
- **Integration role**
  - Shared auth/transport setup for pull/push/resolve command paths and transfer subsystem credential injection.
- **Risks**
  - `InsecureSkipVerify` weakens TLS validation.
  - Credentials are static and scoped by exact ref string; mismatch can lead to auth failures in multi-ref workflows.
  - Password prompt uses terminal echo control; non-interactive environments may fail.
- **Study notes**
  - `http-dump` hooks client update for request/response dumping; useful for registry troubleshooting but sensitive for secrets/log hygiene.

---

### `sources/virtualization-containers/containerd/cmd/ctr/commands/signals.go`
- **Purpose**: Generic signal forwarding from `ctr` process to container task.
- **Important symbols/config**
  - `killer` interface: `Kill(context.Context, syscall.Signal, ...containerd.KillOpts) error`
  - `ForwardAllSignals(ctx, task)`:
    - `signal.Notify(sigc)` captures all signals
    - ignores platform-defined ignorable signals
    - forwards via `task.Kill`
    - stops loop on `errdefs.IsNotFound`
  - `StopCatch(sigc)`: `signal.Stop` + `close`.
- **Dependencies**
  - stdlib `os/signal/syscall/context`, `containerd client` kill opts, `errdefs`, `log`.
- **Integration role**
  - Used by run/attach-style command flows to preserve expected signal semantics between CLI and container process.
- **Risks**
  - Type assertion `s.(syscall.Signal)` assumes delivered signals fit; atypical signal implementations could panic.
  - Channel closure requires callers to coordinate lifecycle to avoid send-on-closed misuse patterns elsewhere.
- **Study notes**
  - Buffered channel (`128`) reduces dropped signals under bursts; still finite.

---

### `sources/virtualization-containers/containerd/cmd/ctr/commands/signals_linux.go`
- **Purpose**: Linux-specific signal ignore policy.
- **Important symbols/config**
  - `canIgnoreSignal(s)` returns true only for `unix.SIGURG`.
- **Dependencies**
  - `golang.org/x/sys/unix`.
- **Integration role**
  - Filters noisy/non-actionable Linux signal(s) before forwarding to container tasks.
- **Risks**
  - Ignore list is minimal and explicit; if kernel/runtime behavior changes, this may need expansion.
- **Study notes**
  - Keep paired with generic `ForwardAllSignals` logic when reasoning about observed signal forwarding behavior on Linux.

---

### `sources/virtualization-containers/containerd/cmd/ctr/commands/signals_notlinux.go`
- **Purpose**: Non-Linux fallback for signal ignore policy.
- **Important symbols/config**
  - Build tag `//go:build !linux`
  - `canIgnoreSignal(_)=false`
- **Dependencies**
  - stdlib `os`.
- **Integration role**
  - Ensures all caught signals are candidates for forwarding on non-Linux platforms.
- **Risks**
  - No platform-specific filtering may pass through signals that are benign/noisy on some OSes.
- **Study notes**
  - Behavior intentionally conservative; platform-specific tuning would require new per-OS files.

