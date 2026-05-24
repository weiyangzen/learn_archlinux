# Research: sources/virtualization-containers/podman/pkg/bindings/containers/types_mountedcontainerpaths_options.go

Source group: `group-034679-183625daa214`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `archive.go`
- **Purpose:** Container filesystem archive binding: `Stat` (`HEAD /containers/{id}/archive`), upload (`PUT`) via `CopyFromArchive*`, download (`GET`) via `CopyToArchive`.
- **Important symbols/config:** `copy.ExtractFileInfoFromHeader`, `types.ContainerStatReport`, `copy.ErrENOENT`; `CopyOptions.ToParams()` plus `path` query.
- **Dependencies/integration:** Uses shared `bindings.GetClient(ctx)` and HTTP API contract; returns deferred copy closures (`types.ContainerCopyFunc`) so callers control transfer timing.
- **Risks/study notes:** `Stat` may return non-nil stat + error (symlink edge case); closure-based copy means resource lifetime depends on caller invoking returned func; `CopyToArchive` keeps response open until closure executes.

### `attach.go`
- **Purpose:** Interactive attach/exec attach transport, stream demux, TTY raw mode, resize handling, and HTTP upgrade plumbing.
- **Important symbols/config:** `Attach`, `ExecStartAndAttach`, `DemuxHeader`, `DemuxFrame`, `ResizeContainerTTY`, `ResizeExecTTY`, `newUpgradeRequest`; detach keys parsed by `term.ToBytes`.
- **Dependencies/integration:** Depends on `Inspect` for TTY detection, `detach.Copy`, `define.ErrDetach`, OS terminal helpers (`makeRawTerm`, `notifyWinChange`, `getTermSize`), and package-level `json` var (from `exec.go`).
- **Risks/study notes:** Documented goroutine leak on stdin reads; `newUpgradeRequest` mutates shared HTTP transport (explicit race warning) and doesn’t restore it; multiplex channel mapping must stay aligned with server protocol; nil-interface checks rely on reflection.

### `checkpoint.go`
- **Purpose:** Bindings for container checkpoint/restore endpoints, including archive export/import flows.
- **Important symbols/config:** `CheckpointOptions` with special `"export"` handling; `RestoreOptions` supports deprecated `ImportAchive` fallback and repeated `publishPorts`.
- **Dependencies/integration:** Calls `/containers/{id}/checkpoint` and `/containers/{id}/restore`; writes exported checkpoint bytes to local file; can post archive body on restore.
- **Risks/study notes:** `Restore` opens import file as `io.Reader` without explicit close (potential FD leak); checkpoint export path uses `os.O_RDWR|os.O_CREATE` but no truncate, so stale tail bytes are possible if overwriting shorter output.

### `commit.go`
- **Purpose:** Commit container to image (`POST /commit`) with optional streamed build-like output parsing.
- **Important symbols/config:** `CommitOptions` (`Repo`, `Tag`, `Changes`, `Stream`, `Config` body); `iidRegex` detects image ID lines; decodes `images.BuildResponse`.
- **Dependencies/integration:** Uses shared `json` decoder var and image bindings response schema; writes stream lines to `os.Stderr`.
- **Risks/study notes:** Stream ID detection via regex on stderr text is brittle to format changes; mixed handling (`response.Process(err)`) is odd but typically benign; context-cancel path may return before final ID is parsed.

### `containers.go`
- **Purpose:** Main container lifecycle/query binding surface: list/prune/remove/inspect/start/stop/restart/pause/unpause/wait/export/init/stats/top/etc.
- **Important symbols/config:** `ErrLostSync`; pervasive `options.ToParams()`; `Wait` conflict guard for `Condition` vs `Conditions`; `Stop` handles `Ignore` + 404; `Stats` emits `types.ContainerStatsReport` channel stream.
- **Dependencies/integration:** Central integration layer to Podman REST endpoints and domain/report structs (`define`, `handlers`, `reports`, `types`).
- **Risks/study notes:** `Stats` goroutine can block if consumer stops reading; `goto` loop intentionally flattens stream logic; `Exists` ignores response payload and maps success->bool; `ShouldRestart` is hardcoded deprecated stub.

### `create.go`
- **Purpose:** Container creation from `specgen.SpecGenerator`.
- **Important symbols/config:** `CreateWithSpec`; marshals with `jsoniter.MarshalToString`; posts to `/containers/create`.
- **Dependencies/integration:** Bridges specgen model to remote API; returns `types.ContainerCreateResponse`.
- **Risks/study notes:** `CreateOptions` currently unused placeholder; payload serialization path should stay aligned with server specgen expectations.

### `diff.go`
- **Purpose:** Get filesystem changes for a container (`/containers/{id}/changes`).
- **Important symbols/config:** `DiffOptions` (`Parent`, `DiffType`).
- **Dependencies/integration:** Returns `[]archive.Change` from storage archive package.
- **Risks/study notes:** Behavior depends heavily on backend interpretation of `Parent`/`DiffType`; client logic is thin pass-through.

### `exec.go`
- **Purpose:** Exec session lifecycle bindings: create, inspect, start(detached), remove.
- **Important symbols/config:** Package-level `json` (`jsoniter.ConfigCompatibleWithStandardLibrary`), `ExecCreate`, `ExecInspect`, `ExecStart`, `ExecRemove`.
- **Dependencies/integration:** Uses handlers/define/types schemas and API version gate in `ExecRemove` (requires server >= 4.8).
- **Risks/study notes:** Global `json` var is cross-file coupling (used by `attach.go`, `commit.go`); `ExecStart` forces detach mode always.

### `healthcheck.go`
- **Purpose:** Run container healthcheck and decode status.
- **Important symbols/config:** `RunHealthCheck` -> `define.HealthCheckResults`.
- **Dependencies/integration:** Simple `GET /containers/{id}/healthcheck` wrapper.
- **Risks/study notes:** No option usage yet; endpoint behavior entirely server-defined.

### `logs.go`
- **Purpose:** Stream container logs and demux multiplexed frames to stdout/stderr string channels.
- **Important symbols/config:** `Logs`, `DemuxHeader`, `DemuxFrame`; defaults `stdout=true` if neither stdout/stderr requested.
- **Dependencies/integration:** Reuses attach demux protocol; REST endpoint `/containers/{id}/logs`.
- **Risks/study notes:** Sends on caller-provided channels synchronously (can deadlock if unconsumed); infinite follow modes rely on caller cancellation/server EOF.

### `mount.go`
- **Purpose:** Mount/unmount container rootfs and list mounted container paths.
- **Important symbols/config:** `Mount`, `Unmount`, `GetMountedContainerPaths`.
- **Dependencies/integration:** Endpoints `/mount`, `/unmount`, `/showmounted`.
- **Risks/study notes:** Thin wrappers; lifecycle correctness (not mounting running states, cleanup) enforced by server.

### `rename.go`
- **Purpose:** Rename existing container.
- **Important symbols/config:** `RenameOptions.Name` (required logically), `POST /containers/{id}/rename`.
- **Dependencies/integration:** Standard options->params pattern.
- **Risks/study notes:** Missing `Name` validation client-side; relies on server error reporting.

### `term_unix.go`
- **Purpose:** Unix terminal primitives for attach/exec.
- **Important symbols/config:** `makeRawTerm`, `notifyWinChange` via `SIGWINCH`, `getTermSize`.
- **Dependencies/integration:** `golang.org/x/term`, Podman signal alias package.
- **Risks/study notes:** `signal.Notify` registration cleanup is context-driven elsewhere; ensure caller drains channel.

### `term_windows.go`
- **Purpose:** Windows terminal primitives and resize simulation.
- **Important symbols/config:** Enables VT input mode attempt; `notifyWinChange` polls every 250ms.
- **Dependencies/integration:** `x/sys/windows`, `x/term`, Podman signal alias.
- **Risks/study notes:** Poll-based resize can lag and adds periodic overhead; console mode handling may vary across terminals.

### `types.go`
- **Purpose:** Canonical option structs for container bindings and generator source for fluent methods.
- **Important symbols/config:** Pointer fields indicate “set vs unset”; schema tags (`condition`, `copyUIDGID`, `schema:"-"`), deprecated typo `ImportAchive`, attach/exec stream option types.
- **Dependencies/integration:** `go:generate` drives `types_*_options.go` via internal util reflection.
- **Risks/study notes:** Backward-compat typo fields increase complexity; pointer-heavy API requires careful nil handling; comments reveal intended server parameter names.

### `types_attach_options.go`
- **Purpose:** Generated fluent API for `AttachOptions`.
- **Important symbols/config:** `Changed`, `ToParams`, `With*/Get*` for `DetachKeys`, `Logs`, `Stream`.
- **Dependencies/integration:** `bindings/internal/util` reflection for param encoding.
- **Risks/study notes:** Generated file should not be hand-edited; behavior correctness depends on util’s pointer/set detection.

### `types_checkpoint_options.go`
- **Purpose:** Generated builder/getter helpers for `CheckpointOptions`.
- **Important symbols/config:** Covers checkpoint flags like `WithPreCheckpoint`, `WithWithPrevious`, `WithFileLocks`.
- **Dependencies/integration:** Encodes query params through `util.ToParams`.
- **Risks/study notes:** Field naming (`WithWithPrevious`) reflects source struct awkwardness; regeneration required after struct changes.

### `types_commit_options.go`
- **Purpose:** Generated accessors for commit options, including `io.Reader` config body.
- **Important symbols/config:** `WithConfig(io.Reader)`, stream/squash/repo/tag setters.
- **Dependencies/integration:** Used by `commit.go` before param/body split.
- **Risks/study notes:** `Config` excluded from URL params by struct tag in source; caller must ensure reader lifetime.

### `types_copy_options.go`
- **Purpose:** Generated helpers for archive copy options.
- **Important symbols/config:** `Chown`, `Rename` map, `NoOverwriteDirNonDir`.
- **Dependencies/integration:** Used by `CopyFromArchiveWithOptions`.
- **Risks/study notes:** Rename map serialization semantics depend on util encoder/server contract.

### `types_create_options.go`
- **Purpose:** Generated boilerplate for empty `CreateOptions`.
- **Important symbols/config:** Only `Changed`/`ToParams`.
- **Dependencies/integration:** Maintains API consistency despite no fields.
- **Risks/study notes:** Placeholder indicates future extensibility; currently unused in request construction.

### `types_diff_options.go`
- **Purpose:** Generated helpers for `DiffOptions`.
- **Important symbols/config:** `Parent`, `DiffType` setters/getters.
- **Dependencies/integration:** Query generation for `diff.go`.
- **Risks/study notes:** Invalid `DiffType` values are not client-validated.

### `types_execinspect_options.go`
- **Purpose:** Generated boilerplate for empty `ExecInspectOptions`.
- **Important symbols/config:** `Changed`, `ToParams`.
- **Dependencies/integration:** Keeps interface parity for inspect API.
- **Risks/study notes:** No fields; all behavior server-side.

### `types_execremove_options.go`
- **Purpose:** Generated helpers for `ExecRemoveOptions`.
- **Important symbols/config:** `Force` setter/getter.
- **Dependencies/integration:** Used by `ExecRemove` body construction.
- **Risks/study notes:** Option still version-gated by runtime check in `exec.go`.

### `types_execstart_options.go`
- **Purpose:** Generated boilerplate for empty `ExecStartOptions`.
- **Important symbols/config:** `Changed`, `ToParams`.
- **Dependencies/integration:** `ExecStart` currently ignores options content.
- **Risks/study notes:** Future fields can be added without signature change.

### `types_execstartandattach_options.go`
- **Purpose:** Generated fluent API for attach streams and booleans during exec-start-attach.
- **Important symbols/config:** Stream fields are pointers (`*io.Writer`, `*io.Writer`, `*bufio.Reader`) with `With*/Get*`.
- **Dependencies/integration:** Consumed heavily by `ExecStartAndAttach`.
- **Risks/study notes:** `GetInputStream` returns `bufio.Reader` value (copy), while caller code uses pointer field directly in places; this mixed semantics is easy to misuse.

### `types_exists_options.go`
- **Purpose:** Generated helpers for existence-check options.
- **Important symbols/config:** `External` flag.
- **Dependencies/integration:** Used by `Exists`.
- **Risks/study notes:** Only affects query construction.

### `types_export_options.go`
- **Purpose:** Generated boilerplate for empty export options.
- **Important symbols/config:** `Changed`, `ToParams`.
- **Dependencies/integration:** `Export` currently ignores options.
- **Risks/study notes:** Placeholder only.

### `types_healthcheck_options.go`
- **Purpose:** Generated boilerplate for empty healthcheck options.
- **Important symbols/config:** `Changed`, `ToParams`.
- **Dependencies/integration:** `RunHealthCheck` does not use params today.
- **Risks/study notes:** No client-side knobs.

### `types_init_options.go`
- **Purpose:** Generated boilerplate for empty init options.
- **Important symbols/config:** `Changed`, `ToParams`.
- **Dependencies/integration:** `ContainerInit` ignores options currently.
- **Risks/study notes:** Future extension point.

### `types_inspect_options.go`
- **Purpose:** Generated helpers for inspect options.
- **Important symbols/config:** `Size` setter/getter.
- **Dependencies/integration:** Used by `Inspect` and attach preflight inspect call.
- **Risks/study notes:** Size collection can be expensive; caller controls via pointer set/unset.

### `types_kill_options.go`
- **Purpose:** Generated helpers for signal selection in kill API.
- **Important symbols/config:** `Signal` setter/getter.
- **Dependencies/integration:** Query params for `Kill`.
- **Risks/study notes:** No client validation for signal names.

### `types_list_options.go`
- **Purpose:** Generated helpers for list filters and projection flags.
- **Important symbols/config:** `All`, `External`, `Filters`, `Last`, `Namespace`, `Size`, `Sync`.
- **Dependencies/integration:** Directly drives `/containers/json` query.
- **Risks/study notes:** Complex filter map shape must match server expectations.

### `types_log_options.go`
- **Purpose:** Generated helpers for log query controls.
- **Important symbols/config:** `Follow`, `Since`, `Stdout`, `Stderr`, `Tail`, `Timestamps`, `Until`.
- **Dependencies/integration:** Used by `Logs`.
- **Risks/study notes:** Time/string format validity is server-validated, not client-validated.

### `types_mount_options.go`
- **Purpose:** Generated boilerplate for empty mount options.
- **Important symbols/config:** `Changed`, `ToParams`.
- **Dependencies/integration:** Mount call currently no params.
- **Risks/study notes:** Placeholder only.

### `types_mountedcontainerpaths_options.go`
- **Purpose:** Generated boilerplate for empty show-mounted options.
- **Important symbols/config:** `Changed`, `ToParams`.
- **Dependencies/integration:** `GetMountedContainerPaths` uses no params now.
- **Risks/study notes:** Placeholder only.

### `types_pause_options.go`
- **Purpose:** Generated boilerplate for empty pause options.
- **Important symbols/config:** `Changed`, `ToParams`.
- **Dependencies/integration:** `Pause` ignores options.
- **Risks/study notes:** Placeholder only.

### `types_prune_options.go`
- **Purpose:** Generated helpers for prune filter map.
- **Important symbols/config:** `Filters` setter/getter.
- **Dependencies/integration:** Used in prune endpoint query.
- **Risks/study notes:** Filter keys/values are opaque strings; compatibility tied to server parser.

### `types_remove_options.go`
- **Purpose:** Generated helpers for container remove flags.
- **Important symbols/config:** `Depend`, `Ignore`, `Force`, `Volumes`, `Timeout`.
- **Dependencies/integration:** Drives `/containers/{id}` delete parameters.
- **Risks/study notes:** Timeout/force interplay semantics defined server-side.

### `types_rename_options.go`
- **Purpose:** Generated helpers for rename target.
- **Important symbols/config:** `Name` setter/getter.
- **Dependencies/integration:** Required by `Rename`.
- **Risks/study notes:** Missing name not caught until request processing.

### `types_resizeexectty_options.go`
- **Purpose:** Generated helpers for exec TTY resize.
- **Important symbols/config:** `Height`, `Width`.
- **Dependencies/integration:** Used by `ResizeExecTTY` and resize watcher.
- **Risks/study notes:** Zero values vs unset rely on pointer semantics.

### `types_resizetty_options.go`
- **Purpose:** Generated helpers for container TTY resize.
- **Important symbols/config:** `Height`, `Width`, `Running`.
- **Dependencies/integration:** `resizeTTY` hard-sets `running=true` regardless of options object.
- **Risks/study notes:** Potential confusion: caller-set `Running` can be overridden by runtime code path.

### `types_restart_options.go`
- **Purpose:** Generated helpers for restart timeout.
- **Important symbols/config:** `Timeout` setter/getter.
- **Dependencies/integration:** Query parameter for `Restart`.
- **Risks/study notes:** Units (seconds) implicit from API docs/comments, not encoded in type.

### `types_restore_options.go`
- **Purpose:** Generated helpers for restore options including deprecated typo field.
- **Important symbols/config:** Both `ImportAchive` and `ImportArchive`, plus networking/ports/file-lock flags.
- **Dependencies/integration:** `Restore` consumes these and does special import handling.
- **Risks/study notes:** Dual import fields increase ambiguity; client prioritization logic lives in `checkpoint.go`.

### `types_shouldrestart_options.go`
- **Purpose:** Generated boilerplate for deprecated `ShouldRestart` options.
- **Important symbols/config:** `Changed`, `ToParams`.
- **Dependencies/integration:** Function is stubbed to always false.
- **Risks/study notes:** Legacy compatibility artifact only.

### `types_start_options.go`
- **Purpose:** Generated helpers for start options.
- **Important symbols/config:** `DetachKeys`, `Recursive`.
- **Dependencies/integration:** Used by `Start`.
- **Risks/study notes:** Detach key syntax validity handled server-side/terminal layer.

### `types_stats_options.go`
- **Purpose:** Generated helpers for stats controls.
- **Important symbols/config:** `All`, `Stream`, `Interval`.
- **Dependencies/integration:** Used by `Stats` stream setup.
- **Risks/study notes:** `Stream` unset defaults to true in caller logic unless changed.

### `types_stop_options.go`
- **Purpose:** Generated helpers for stop behavior.
- **Important symbols/config:** `Ignore`, `Timeout`.
- **Dependencies/integration:** Used by `Stop` including local 404 ignore branch.
- **Risks/study notes:** Ignore handling split between client and server could hide missing-container issues.

### `types_top_options.go`
- **Purpose:** Generated helpers for top descriptors.
- **Important symbols/config:** `Descriptors []string`.
- **Dependencies/integration:** `Top` maps descriptors into repeated `ps_args` query params.
- **Risks/study notes:** Descriptor vocabulary is backend-dependent.

### `types_unmount_options.go`
- **Purpose:** Generated boilerplate for empty unmount options.
- **Important symbols/config:** `Changed`, `ToParams`.
- **Dependencies/integration:** `Unmount` currently parameterless.
- **Risks/study notes:** Placeholder only.

### `types_unpause_options.go`
- **Purpose:** Generated boilerplate for empty unpause options.
- **Important symbols/config:** `Changed`, `ToParams`.
- **Dependencies/integration:** `Unpause` ignores options.
- **Risks/study notes:** Placeholder only.

### `types_wait_options.go`
- **Purpose:** Generated helpers for wait conditions and polling interval.
- **Important symbols/config:** `Conditions` (`schema:"condition"`), deprecated `Condition []define.ContainerStatus`.
- **Dependencies/integration:** `Wait` enforces mutual exclusion and rewrites params key (`conditions` -> `condition`).
- **Risks/study notes:** Backward-compat path is easy to misuse; mixed new/deprecated fields explicitly rejected.

### `update.go`
- **Purpose:** Container update binding for restart policy, resource/env/health/device/rlimit updates.
- **Important symbols/config:** `types.ContainerUpdateOptions` projected into query params (`restartPolicy`, `restartRetries`) plus JSON body `handlers.UpdateEntities`.
- **Dependencies/integration:** Uses `jsoniter` serialization and `/containers/{id}/update` endpoint.
- **Risks/study notes:** Nil-check pattern means only changed subsets are sent; caller must ensure `NameOrID` is set (no local validation).

