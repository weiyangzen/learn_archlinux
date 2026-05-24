# Research: sources/virtualization-containers/podman/cmd/podman/system/reset_machine_unsupported.go

Source group: `group-034583-8699170be921`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/check.go`
- **Purpose:** Implements `podman system check` to detect storage corruption and optionally repair/remove damaged images/containers/layers.
- **Key symbols/config:** `checkOptions` (`types.SystemCheckOptions`), flags `--quick`, `--repair`, `--force`, `--max`; `printSystemCheckResults`; post-repair recheck logic.
- **Dependencies:** Cobra CLI, `registry.ContainerEngine().SystemCheck`, `types.SystemCheckReport`, `go-multierror` for grouped error printing.
- **Integration role:** Registers under `systemCmd`; bridges CLI flags to engine-level storage consistency checks and returns non-zero on detected damage.
- **Risks:** Global `checkOptions` reuse across invocations in-process; textual output uses `fmt.Printf` (not structured); error-only signal via `response.Errors` may hide granular severity.
- **Study notes:** Repair mode does a second check with repair flags disabled; `--max` only applied when explicitly changed.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/connection.go`
- **Purpose:** Defines `podman system connection` command group for remote API destination management.
- **Key symbols/config:** `ConnectionCmd` with `validate.NoOp` pre/post hooks and `validate.SubCommandExists` run handler.
- **Dependencies:** Cobra, registry command registration, validate helpers.
- **Integration role:** Parent namespace for subcommands that manage connections; intentionally avoids engine creation at group level.
- **Risks:** None substantial in this file; behavior delegated entirely to subcommands.
- **Study notes:** `TraverseChildren: false` indicates normal subcommand dispatch without forced parent traversal semantics.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/context.go`
- **Purpose:** Hidden alias/group command `podman system context` for remote destination management.
- **Key symbols/config:** `ContextCmd` mirrors connection semantics; `Hidden: true`.
- **Dependencies:** Cobra, registry, validate helpers.
- **Integration role:** Compatibility/legacy entrypoint; command registered without explicit `Parent` in this file.
- **Risks:** Hidden command discoverability is low; potential command-tree differences due to missing `Parent` here (depends on wider registry wiring).
- **Study notes:** Same no-op pre/post run pattern as `connection`.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/df.go`
- **Purpose:** Implements `podman system df` summary/verbose disk-usage reporting with optional template/JSON output.
- **Key symbols/config:** `dfOptions` (`entities.SystemDfOptions`), flags `--verbose`, `--format`; wrappers `dfImage/dfContainer/dfVolume/dfSummary`; custom `MarshalJSON` for Docker compatibility.
- **Dependencies:** engine `SystemDf`, `report` formatter, `docker/go-units`, shared `json` var from package, completion helpers.
- **Integration role:** Converts raw usage reports into CLI tables/JSON and human-readable sizes/durations.
- **Risks:** Slicing IDs to 12 chars assumes minimum length (`ImageID[0:12]`, `ContainerID[0:12]`); summary “active volumes” sums `Links` (not count of attached volumes), which may surprise readers.
- **Study notes:** Enforces `--format` and `--verbose` mutual exclusion in runtime check, not flag parser.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/dial_stdio.go`
- **Purpose:** Hidden plumbing command to proxy stdio to daemon stream (`podman system dial-stdio`), mainly for remote transport integration.
- **Key symbols/config:** `runDialStdio`, `copier`, `halfReadCloser/halfWriteCloser` abstractions, wrappers for half-close semantics.
- **Dependencies:** bindings connection/client dialer, `io.Copy`, `logrus` for close errors.
- **Integration role:** Establishes raw stream and bi-directional copy between local stdio and remote daemon connection.
- **Risks:** Requires dialer to implement expected half-close interfaces; otherwise hard error. Concurrency order can return early on stream->stdout path while stdin goroutine is still winding down.
- **Study notes:** Code adapted from Docker CLI; preserves socket half-close behavior to avoid deadlocks.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/events.go`
- **Purpose:** Implements `podman events` and `podman system events` stream/history output.
- **Key symbols/config:** `eventOptions` (`entities.EventsOptions`), flags `--filter`, `--format`, `--stream`, `--since`, `--until`, `--no-trunc`; local `Event` DTO and `ToJSONString`.
- **Dependencies:** engine `Events`, libpod `events` types, `report` templating, `logrus`.
- **Integration role:** Creates event channel, runs engine producer, formats each event as human/template/JSON.
- **Risks:** Global option vars shared by both command registrations; malformed template errors are runtime; stream loops until channel closes.
- **Study notes:** Sets `FromStart` automatically when `since/until` used.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/hyperv_prep_windows.go`
- **Purpose:** Windows remote-only admin utility to prepare/reset/check Hyper-V vsock registry and Hyper-V Administrators membership.
- **Key symbols/config:** build tag `windows && remote`; `hyperv-prep` flags `--status`, `--reset`, `--force`, `--mounts`; workflows `doPreparation*`, `doStatus*`, `doReset*`.
- **Dependencies:** Hyper-V/vsock/windows machine packages, `os/user`, interactive stdin prompts.
- **Integration role:** Host-prep bridge for non-admin Podman machine lifecycle support on Hyper-V.
- **Risks:** Prompt handling uses `strings.ToLower(answer)[0]` and can panic on empty input; privilege-sensitive operations rely on runtime checks; partial reset may leave mixed state when some removals fail.
- **Study notes:** `--status` intentionally runs without admin rights; uses `errors.Join` to surface multiple registry removal failures.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/info.go`
- **Purpose:** Implements `podman info` and `podman system info` output in YAML (default), JSON, or template.
- **Key symbols/config:** `inFormat`, hidden legacy `--debug`, `infoReport` embedding `define.Info` plus optional client version for remote mode.
- **Dependencies:** engine `Info`, `define.GetVersion`, `report`, `yaml`.
- **Integration role:** Normalizes host+client metadata, especially for remote clients.
- **Risks:** `--debug` is hidden no-op but still present (possible user confusion); template execution is runtime-only validated.
- **Study notes:** For remote, sets `info.Host.ServiceIsRemote=true` and fills `Client`.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/locks.go`
- **Purpose:** Hidden diagnostic command for lock conflicts/held locks in libpod.
- **Key symbols/config:** `runLocks` prints `report.LockConflicts` and `report.LocksHeld`.
- **Dependencies:** engine `Locks`, fmt output.
- **Integration role:** Operational troubleshooting aid; recommends `podman system renumber` on conflicts.
- **Risks:** Output formatting typo (`"following\n:"`) may render awkwardly; no structured output for automation.
- **Study notes:** Read-only diagnostic path, no mutation.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/migrate.go`
- **Purpose:** Non-remote command to migrate containers/runtime metadata across Podman versions.
- **Key symbols/config:** build tag `!remote`; flags `--new-runtime`, `--migrate-db`; `migrateOptions` (`entities.SystemMigrateOptions`).
- **Dependencies:** engine `Migrate`, registry annotations (`ABIMode`, `NoMoveProcess`).
- **Integration role:** CLI front-end for upgrade/migration operations.
- **Risks:** High-impact operation with minimal local validation; safety checks are delegated to engine.
- **Study notes:** Database migration toggle explicitly supports BoltDB -> SQLite path.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/prune.go`
- **Purpose:** Implements `podman system prune` for removing unused resources.
- **Key symbols/config:** `pruneOptions` (`entities.SystemPruneOptions`), flags `--force`, `--all`, `--external`, `--build`, `--volumes`, `--filter`; warning text builder.
- **Dependencies:** engine `SystemPrune`, filter parser, result printers in `utils`, `docker/go-units`.
- **Integration role:** Orchestrates prune request and prints per-resource deletion results plus reclaimed space.
- **Risks:** Confirmation input indexing `answer[0]` can panic on empty line; external mode skips confirmation and reclaimed-space print; many behaviors controlled by engine semantics.
- **Study notes:** Filter parsing centralized via `parse.FilterArgumentsIntoFilters`.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/renumber.go`
- **Purpose:** Non-remote command to remap lock numbers after lock-count config changes.
- **Key symbols/config:** build tag `!remote`; `renumber` command with ABIMode annotation.
- **Dependencies:** engine `Renumber`.
- **Integration role:** Admin repair command connected to lock conflict remediation.
- **Risks:** Potentially disruptive migration operation without local guardrails.
- **Study notes:** Pairs naturally with diagnostics from hidden `system locks`.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/reset.go`
- **Purpose:** Non-remote destructive reset of podman storage/resources/machines.
- **Key symbols/config:** `system reset` with `--force`; interactive warning includes graph/run roots and external containers.
- **Dependencies:** engine `ContainerListExternal`, `Info`, `Reset`; buildah `volumes.CleanCacheMount`; `resetMachine()`.
- **Integration role:** Full local-state wipe entrypoint.
- **Risks:** Uses `os.Exit` in command handler (hard to test/reuse); prompt input indexing can panic on empty line; errors mostly logged and process exits, limiting structured failure handling.
- **Study notes:** Command uses `Run` (not `RunE`) because it exits process intentionally after cleanup path.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/reset_machine.go`
- **Purpose:** Architecture-gated helper for machine shutdown/removal during reset on local builds.
- **Key symbols/config:** build tag `(amd64 || arm64) && !remote`; provider lifecycle calls, connection cleanup, guarded directory removal.
- **Dependencies:** machine provider/env/vmconfig/shim/connection packages, utils filesystem removal helpers, logrus.
- **Integration role:** Extends `system reset` to include podman-machine artifacts and provider-specific cleanup.
- **Risks:** Many non-fatal errors are logged and cleanup continues, so partial residual state is possible.
- **Study notes:** Intentionally continues even if machine config JSON is unreadable.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/reset_machine_unsupported.go`
- **Purpose:** No-op fallback `resetMachine` on unsupported architectures.
- **Key symbols/config:** build tag `!amd64 && !arm64`.
- **Dependencies:** none.
- **Integration role:** Keeps `system reset` buildable everywhere without machine-removal implementation.
- **Risks:** Machine artifacts (if any) are not cleaned on unsupported targets.
- **Study notes:** Explicitly returns `nil` to avoid reset failure.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/service.go`
- **Purpose:** Linux/FreeBSD non-remote CLI for launching Podman API service.
- **Key symbols/config:** flags `--time` (`--timeout` alias), `--cors`, hidden `--pprof-address`, `--tls-cert`, `--tls-key`, `--tls-client-ca`; `resolveAPIURI`.
- **Dependencies:** rootless/systemd/util helpers, URI parsing, syscall unlink/umask handling, `restService`.
- **Integration role:** High-level command parses options, resolves endpoint precedence, validates TLS arg pairs, delegates server startup.
- **Risks:** Socket cleanup (`unlink`) can fail and abort startup; TCP without TLS allowed (warned later), which can expose insecure API.
- **Study notes:** URI precedence is explicit: CLI arg > `PODMAN_SOCKET` > socket activation > rootless runtime dir > default root address.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/service_abi.go`
- **Purpose:** ABI-mode service runtime implementation: listener setup, runtime bootstrap, server lifecycle.
- **Key symbols/config:** `restService`; socket activation handling (`LISTEN_PID/FDS`), URI scheme switch (`unix`/`tcp`), env unsetting, stdin redirection to `/dev/null`.
- **Dependencies:** infra runtime, systemd activation, API server package, `net/url`, `unix.Dup2`.
- **Integration role:** Core server execution path behind `system service`.
- **Risks:** Assumes exactly one socket-activated FD; TLS not enforced for TCP (warn only); startup can fail on malformed URI/listener creation.
- **Study notes:** Calls `maybeMoveToSubCgroup` and `maybeStartServiceReaper` for platform-specific behavior.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/service_abi_common.go`
- **Purpose:** FreeBSD stubs for Linux-specific service helpers.
- **Key symbols/config:** `maybeStartServiceReaper` and `maybeMoveToSubCgroup` no-op.
- **Dependencies:** none.
- **Integration role:** Satisfies shared calls in `service_abi.go` on non-Linux.
- **Risks:** None in file; behavior differences are intentional.
- **Study notes:** Documents why reaper/cgroup steps are Linux-only.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/service_abi_linux.go`
- **Purpose:** Linux implementations for service helper hooks.
- **Key symbols/config:** starts `servicereaper`; best-effort `cgroups.MaybeMoveToSubCgroup`.
- **Dependencies:** common `cgroups`, `servicereaper`, logrus.
- **Integration role:** Linux runtime hygiene for API service process behavior.
- **Risks:** Subcgroup move failures only logged at debug; silent operational differences possible.
- **Study notes:** Reaper is specifically tied to rootless networking needs.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/system.go`
- **Purpose:** Defines top-level `podman system` command and package-wide JSON library alias.
- **Key symbols/config:** `json = registry.JSONLibrary()`, `systemCmd` with `validate.SubCommandExists`.
- **Dependencies:** Cobra, registry, validate.
- **Integration role:** Parent command node for all `system/*` subcommands; shared JSON backend abstraction point.
- **Risks:** Shared package-level `json` increases hidden coupling across files.
- **Study notes:** Subcommands append themselves to global `registry.Commands` in init-time registration.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/unshare.go`
- **Purpose:** Implements `podman unshare` to run commands in modified user namespace (rootless-focused).
- **Key symbols/config:** `unshareOptions` with `--rootless-netns`; shell fallback when no command provided.
- **Dependencies:** rootless detection, engine `Unshare`, OS exec error adapter.
- **Integration role:** Utility command for namespace-aware debugging/scripts.
- **Risks:** Hard failure when not rootless; requires `$SHELL` if no command args.
- **Study notes:** `flags.SetInterspersed(false)` preserves command arg parsing semantics after options.

## FILE: `sources/virtualization-containers/podman/cmd/podman/system/version.go`
- **Purpose:** Implements `podman version` output with default template, JSON, or custom template.
- **Key symbols/config:** `versionFormat`, `PrintVersion`, fallback template compatibility by rewriting `.Server.` to client-only fields.
- **Dependencies:** engine `Version`, report formatter, logrus, package `json`.
- **Integration role:** Version-reporting endpoint with backward template compatibility behavior.
- **Risks:** Mutates global `versionFormat` during fallback path; template errors resolved at runtime.
- **Study notes:** Annotation `ParentNSRequired` suggests execution requirements tied to parent namespace setup.

