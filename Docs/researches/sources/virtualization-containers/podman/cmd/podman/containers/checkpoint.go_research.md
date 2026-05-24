# Research: sources/virtualization-containers/podman/cmd/podman/containers/checkpoint.go

Source group: `group-034566-b27625a4d807`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/cmd/podman/containers/attach.go`
- **Purpose:** Implements `podman attach` / `podman container attach` to connect terminal streams to a running container.
- **Key symbols/config:** `attachCommand`, `containerAttachCommand`, global `attachOpts`, flags `--detach-keys`, `--no-stdin`, `--sig-proxy`, `--latest`.
- **Dependencies:** `cobra`, `registry.ContainerEngine().ContainerAttach`, `validate.IDOrLatestArgs`, completion helpers.
- **Integration role:** Thin CLI layer that sanitizes container name (`TrimPrefix("/")`), wires stdio, and delegates to engine.
- **Risks:** Global `attachOpts` is mutated during execution; safe for one-shot CLI, but test suites reusing process must reset state.

## `sources/virtualization-containers/podman/cmd/podman/containers/checkpoint.go`
- **Purpose:** Implements `podman container checkpoint` with CRIU-related options and optional stats output.
- **Key symbols/config:** `checkpointOptions`, compression flag mapping to `archive.{Uncompressed,Gzip,Zstd}`, `--pre-checkpoint`, `--with-previous`, `--print-stats`.
- **Dependencies:** `rootless.IsRootless`, `criu.MemTrack`, `registry.ContainerEngine().ContainerCheckpoint`, shared package `json` object from `container.go`.
- **Integration role:** Validates incompatible flag combinations, invokes engine, prints IDs/raw input or structured statistics.
- **Risks:** Strong runtime preconditions (must be root, CRIU mem tracking support); many option constraints can surprise users.

## `sources/virtualization-containers/podman/cmd/podman/containers/cleanup.go`
- **Purpose:** Cleans residual mounts/network state for containers; can optionally remove container/image.
- **Key symbols/config:** `cleanupOptions` with `--all`, `--exec`, `--rm`, `--rmi`, hidden `--stopped-only`.
- **Dependencies:** `ContainerCleanup` engine API, `logrus` for background/syslog visibility.
- **Integration role:** ABI-only command path (annotation) with explicit error logging for background use.
- **Risks:** `--exec` mode has strict incompatibilities; failure paths rely on log visibility rather than stdout.

## `sources/virtualization-containers/podman/cmd/podman/containers/clone.go`
- **Purpose:** Clones an existing container into a new one, optionally with new name/image and auto-run/destroy behaviors.
- **Key symbols/config:** `ctrClone` (`ContainerCloneOptions`), flags `--destroy`, `--run`, `--force`, plus full create flags.
- **Dependencies:** `pullImage` from create workflow, `ContainerClone` engine API, `define.ErrInvalidArg`.
- **Integration role:** Bridges clone semantics with create-time options.
- **Risks:** `--force` valid only with `--destroy`; arg-count-dependent behavior is dense and easy to misuse.

## `sources/virtualization-containers/podman/cmd/podman/containers/commit.go`
- **Purpose:** Commits container filesystem changes into an image.
- **Key symbols/config:** `commitOptions`, `configFile`, `iidFile`, flags `--change`, `--format`, `--pause`, `--squash`, `--include-volumes`.
- **Dependencies:** `ContainerCommit` engine API, filesystem IO for `--config` and `--iidfile`.
- **Integration role:** CLI/parser wrapper plus post-commit ID persistence.
- **Risks:** Writes IID with mode `0644`; may be too permissive in sensitive environments.

## `sources/virtualization-containers/podman/cmd/podman/containers/container.go`
- **Purpose:** Defines parent `podman container` command and shared package globals.
- **Key symbols/config:** `containerCmd`, `containerConfig`, package-level `json = registry.JSONLibrary()`.
- **Dependencies:** `registry` command registration and config plumbing.
- **Integration role:** Root namespace for all subcommands; shared config/json utilities.
- **Risks:** Shared globals couple many files and make behavior order-sensitive in tests.

## `sources/virtualization-containers/podman/cmd/podman/containers/cp.go`
- **Purpose:** Implements bidirectional and container-to-container copy, including tar streaming via `-`.
- **Key symbols/config:** `cpOpts`, `chown`, helpers `copyFromContainer`, `copyToContainer`, `copyContainerToContainer`, path-resolution utilities.
- **Dependencies:** Engine copy/stat/inspect APIs, Buildah copier (`Get`/`Put`), `archive`, `idtools`, `copy` pkg parsing/resolution.
- **Integration role:** Complex data-plane bridge using `io.Pipe` and parallel producer/consumer (`doCopy`).
- **Risks:** High complexity around path/symlink/`.` semantics; concurrency + pipe error propagation can be subtle.

## `sources/virtualization-containers/podman/cmd/podman/containers/create.go`
- **Purpose:** Implements `podman create` and major shared creation pipeline used by other commands.
- **Key symbols/config:** `cliVals`, `CreateInit`, `pullImage`, `createPodIfNecessary`, `replaceContainer`, `InitContainerType`.
- **Dependencies:** `specgen/specgenutil`, image pull stack, auth checks, pod creation/removal APIs.
- **Integration role:** Central normalization/validation path for container spec construction and optional auto-pod creation.
- **Risks:** Large surface of mutually exclusive flags and remote-mode restrictions; subtle behavior coupling with `run`/`clone`/`update`.

## `sources/virtualization-containers/podman/cmd/podman/containers/diff.go`
- **Purpose:** `podman container diff` wrapper over shared diff subsystem.
- **Key symbols/config:** `diffOpts` (`--format`, `--latest`), sets `Type=define.DiffContainer`.
- **Dependencies:** `cmd/podman/diff` package, validation helper.
- **Integration role:** Container-specific front-end to generic diff engine.
- **Risks:** Minimal; mostly argument-policy enforcement.

## `sources/virtualization-containers/podman/cmd/podman/containers/exec.go`
- **Purpose:** Runs commands in running containers (interactive, detached, no-session variants).
- **Key symbols/config:** `execOpts`, `execDetach`, `execCidFile`, `execNoSession`, `determineTargetCtrAndCmd`, `execWait`.
- **Dependencies:** env parsing (`envLib`), rootless FD inheritance checks, engine exec APIs.
- **Integration role:** Rich exec CLI with stream wiring, env merging, optional wait-before-exec.
- **Risks:** Complex arg resolution (`--latest`, `--cidfile`, positional cmd) and hidden `--wait` logic; stateful globals.

## `sources/virtualization-containers/podman/cmd/podman/containers/exists.go`
- **Purpose:** Exit-code-based existence probe for containers (optionally external storage).
- **Key symbols/config:** `--external`, `ContainerExistsOptions`, sets exit code 1 when absent.
- **Dependencies:** `ContainerExists` API.
- **Integration role:** Script-friendly primitive.
- **Risks:** No output by design; callers must rely on exit code semantics.

## `sources/virtualization-containers/podman/cmd/podman/containers/export.go`
- **Purpose:** Exports container filesystem tar to stdout or file.
- **Key symbols/config:** `outputFile`, `exportOpts.Output`, terminal-stdout refusal safety.
- **Dependencies:** filename validation, `term.IsTerminal`, `ContainerExport`.
- **Integration role:** Safe guardrail around binary stream output.
- **Risks:** Global `outputFile/exportOpts` reuse in-process could persist across tests if not reset.

## `sources/virtualization-containers/podman/cmd/podman/containers/init.go`
- **Purpose:** Initializes container(s) into created-ready state (OCI spec/mount setup).
- **Key symbols/config:** `initOptions` with `--all`/`--latest`, shared `initFlags`.
- **Dependencies:** `ContainerInit`, standard multi-report printing.
- **Integration role:** Lifecycle transition command wrapper.
- **Risks:** Minimal; conventional batch error aggregation.

## `sources/virtualization-containers/podman/cmd/podman/containers/inspect.go`
- **Purpose:** Container-specific inspect command with templating/json formatting.
- **Key symbols/config:** `inspectOpts` (`--size`, `--format`, `--latest`), forced `Type=common.ContainerType`.
- **Dependencies:** shared inspect executor package.
- **Integration role:** Thin typed adapter to generic inspect framework.
- **Risks:** Default format is `"json"`; template mistakes fail at runtime.

## `sources/virtualization-containers/podman/cmd/podman/containers/kill.go`
- **Purpose:** Sends signals to one/many running containers.
- **Key symbols/config:** `killOptions.Signal`, `--all`, `--cidfile`, numeric range check `1..64`.
- **Dependencies:** signal parser, kill API, cidfile reads.
- **Integration role:** Signal dispatch wrapper with validation and batch output.
- **Risks:** Hardcoded signal numeric range policy; behavior differs if cidfiles contain trailing garbage lines.

## `sources/virtualization-containers/podman/cmd/podman/containers/list.go`
- **Purpose:** Adds `podman container list` alias to shared `ps` implementation.
- **Key symbols/config:** `listCmd` (`Aliases: ls`) and shared `listFlagSet`.
- **Dependencies:** delegates entirely to `ps`.
- **Integration role:** Namespace-alias wiring.
- **Risks:** None beyond inherited `ps` behavior.

## `sources/virtualization-containers/podman/cmd/podman/containers/logs.go`
- **Purpose:** Fetches/follows logs for one or more containers.
- **Key symbols/config:** wrapper `logsOptionsWrapper` keeps CLI-only raw time strings; flags `--since/--until/--tail/--follow/--color/--names`.
- **Dependencies:** time parsing via `util.ParseInputTime`, `ContainerLogs` API.
- **Integration role:** Validates remote constraints and translates CLI time strings to typed fields.
- **Risks:** Remote mode restrictions (`latest`/multi-container) are strict; hidden `--details` exists but not surfaced.

## `sources/virtualization-containers/podman/cmd/podman/containers/mount.go`
- **Purpose:** Mounts container rootfs or lists mounted containers.
- **Key symbols/config:** `mountOpts` (`--all`, `--format`, `--no-trunc`, `--latest`), JSON/table output paths.
- **Dependencies:** `ContainerMount` API, `report` package, shared package `json`.
- **Integration role:** Dual mode command: action mode (mount specific/all) and listing mode.
- **Risks:** Truncation assumes IDs length >=12; format accepts only JSON or default table.

## `sources/virtualization-containers/podman/cmd/podman/containers/pause.go`
- **Purpose:** Pauses container processes.
- **Key symbols/config:** `pauseOpts` with filters/all/latest, optional cidfile inputs.
- **Dependencies:** pause API, shared global `filters`.
- **Integration role:** Standard batch command pattern.
- **Risks:** Uses package-global `filters` shared with other commands; cross-command test contamination possible.

## `sources/virtualization-containers/podman/cmd/podman/containers/port.go`
- **Purpose:** Lists port mappings or resolves a specific container port.
- **Key symbols/config:** `portOpts` (`--all`, `--latest`), parser for `PORT[/proto]`, default proto tcp.
- **Dependencies:** `ContainerPort` API, string/range matching logic.
- **Integration role:** Read-only network mapping introspection.
- **Risks:** Match check uses `v.Protocol == userProto` while iterating split protocols; mixed-protocol entries may be mishandled.

## `sources/virtualization-containers/podman/cmd/podman/containers/prune.go`
- **Purpose:** Removes all non-running containers with optional confirmation and filters.
- **Key symbols/config:** `force`, `filter`, prompt logic.
- **Dependencies:** filter parser, prune API, result printer helper.
- **Integration role:** Safety-gated cleanup command.
- **Risks:** Confirmation reads first character of answer; empty input edge behavior depends on newline presence.

## `sources/virtualization-containers/podman/cmd/podman/containers/ps.go`
- **Purpose:** Core container listing engine (`podman ps` and `podman container ps`) with filters, formatters, watch mode.
- **Key symbols/config:** `listOpts`, `filters`, `psReporter`, `portsToString`, `createPsOut`, `checkFlags`.
- **Dependencies:** report framework, sort helpers, terminal clearing, container list API.
- **Integration role:** Central presentation layer for container state and metadata.
- **Risks:** Shared mutable globals across command invocations/tests; duplicated sort call in `ps` path; rich formatting paths increase maintenance burden.

## `sources/virtualization-containers/podman/cmd/podman/containers/ps_test.go`
- **Purpose:** Unit tests for `portsToString` rendering across published/exposed/range/protocol overlap cases.
- **Key symbols/config:** table-driven `Test_portsToString`.
- **Dependencies:** `testify/assert`, libnetwork `PortMapping`.
- **Integration role:** Locks display contract for `ps` ports column.
- **Risks:** Focused only on `portsToString`; broader `ps` output paths untested here.

## `sources/virtualization-containers/podman/cmd/podman/containers/rename.go`
- **Purpose:** Renames an existing container.
- **Key symbols/config:** exact 2 args, `ContainerRenameOptions{NewName}`.
- **Dependencies:** `ContainerRename` API, `utils.RemoveSlash`.
- **Integration role:** Simple identity update command.
- **Risks:** Redundant `len(args)>2` check after `cobra.ExactArgs(2)` is dead logic.

## `sources/virtualization-containers/podman/cmd/podman/containers/restart.go`
- **Purpose:** Restarts containers with timeout, filters, and cidfile support.
- **Key symbols/config:** `restartOpts`, `restartTimeout`, `--running`, `--all`, `--filter`, `--time`.
- **Dependencies:** restart API, shared global `filters`.
- **Integration role:** Stop+start orchestration wrapper.
- **Risks:** Help text says “all non-running” for `--all` on restart (semantics worth verifying against backend).

## `sources/virtualization-containers/podman/cmd/podman/containers/restore.go`
- **Purpose:** Restores containers from checkpoints/images/import archives, optionally printing stats.
- **Key symbols/config:** `restoreOptions`, `--import`, `--import-previous`, `--name`, `--pod`, `--publish`, `--print-stats`.
- **Dependencies:** rootless guard, existence/image detection (`utils.IsCheckpointImage`), restore API, package `json`.
- **Integration role:** Restore-side counterpart to checkpoint with extensive compatibility validation.
- **Risks:** Many mutually constrained flags; behavior depends on detecting whether args refer to existing containers vs checkpoint images.

## `sources/virtualization-containers/podman/cmd/podman/containers/rm.go`
- **Purpose:** Removes containers with force/ignore/dependency/volume/filter/cidfile options and exit-code semantics.
- **Key symbols/config:** `rmOptions`, `removeContainers`, `setExitCode`.
- **Dependencies:** remove API, container error constants, shared `filters`.
- **Integration role:** Core deletion path reused internally (e.g., create `--replace`).
- **Risks:** Mutates `rmOptions` (`Force` implies `Ignore`, `All` implies `Depend`); global option state can leak in-process.

## `sources/virtualization-containers/podman/cmd/podman/containers/run.go`
- **Purpose:** Implements `podman run` end-to-end (pull/create/run/attach/detach/rmi/pod integration).
- **Key symbols/config:** `runOpts`, `runRmi`, stream-attach logic, FD preservation checks, `createPodIfNecessary`.
- **Dependencies:** creation pipeline from `create.go`, auth checks, run API, optional post-run image removal.
- **Integration role:** Main runtime entrypoint combining specgen and execution semantics.
- **Risks:** High option interaction complexity (`--attach`, passthrough log driver, `--rmi`+`--rm`, tty/interactive constraints).

## `sources/virtualization-containers/podman/cmd/podman/containers/runlabel.go`
- **Purpose:** Executes image-label-defined commands (`runlabel` pattern).
- **Key symbols/config:** `runlabelOptionsWrapper`, TLS/auth flags, hidden legacy optional flags.
- **Dependencies:** auth checks, optional TLS verify conversion, runlabel API.
- **Integration role:** Specialized ABI-only bridge for label-driven workflows.
- **Risks:** Hidden/deprecated flags still present; command behavior depends heavily on label contents outside this code.

## `sources/virtualization-containers/podman/cmd/podman/containers/start.go`
- **Purpose:** Starts containers, optionally attach+interactive, with filters/all/latest handling.
- **Key symbols/config:** `startOptions`, `validateStart`, sig-proxy defaulting behavior.
- **Dependencies:** start API, shared `filters`, attach stream wiring.
- **Integration role:** Lifecycle transition with optional foreground attach semantics.
- **Risks:** `sig-proxy` allowed only with attach; validation matrix is nontrivial and easy to regress.

## `sources/virtualization-containers/podman/cmd/podman/containers/stats.go`
- **Purpose:** Streams or snapshots resource stats with table/json/template output.
- **Key symbols/config:** CLI-only `statsOptionsCLI` mapped to backend `ContainerStatsOptions`; `containerStats` formatter methods.
- **Dependencies:** stats channel API, report package, units formatting, package `json`.
- **Integration role:** Real-time observability command with UI formatting layer.
- **Risks:** Continuous stream loop depends on backend channel closure; high-frequency output can be expensive.

## `sources/virtualization-containers/podman/cmd/podman/containers/stop.go`
- **Purpose:** Stops running containers with timeout/filter/cidfile and optional service-mode path.
- **Key symbols/config:** `stopOptions`, hidden `--service`, `stopAsService`.
- **Dependencies:** stop/stop-service APIs, timeout alias normalization, shared `filters`.
- **Integration role:** Standard stop operation plus internal service-specific variant.
- **Risks:** Remote mode disallows `--service`; ignore/cidfile interactions can mask missing-file issues by design.

## `sources/virtualization-containers/podman/cmd/podman/containers/top.go`
- **Purpose:** Shows running processes for a container, supporting descriptor mode and raw `ps` args.
- **Key symbols/config:** `topOptions`, hidden `--list-descriptors`, dynamic help enrichment with descriptor list.
- **Dependencies:** top API, descriptor discovery helper, tabular report writer.
- **Integration role:** Process introspection command with dual UX (descriptors vs pass-through args).
- **Risks:** Parsing ambiguity between descriptors and ps args is delegated; user errors surface at runtime.

## `sources/virtualization-containers/podman/cmd/podman/containers/unmount.go`
- **Purpose:** Unmounts container rootfs (single/all, optional force).
- **Key symbols/config:** `unmountOpts` (`--all`, `--force`, `--latest`), alias `umount`.
- **Dependencies:** unmount API, standard batch error collection.
- **Integration role:** Storage lifecycle maintenance command (ABI mode).
- **Risks:** Force unmount can disrupt concurrent users; no extra safety confirmation.

## `sources/virtualization-containers/podman/cmd/podman/containers/unpause.go`
- **Purpose:** Unpauses previously paused containers.
- **Key symbols/config:** `unpauseOpts`, cidfile support, filters/all/latest.
- **Dependencies:** unpause API, shared `filters`.
- **Integration role:** Inverse operation to `pause`.
- **Risks:** Same shared-global filter-state caveat as `pause/restart/stop/rm/ps`.

## `sources/virtualization-containers/podman/cmd/podman/containers/update.go`
- **Purpose:** Updates mutable container config (resources, healthcheck, restart/env/ulimit/device limits).
- **Key symbols/config:** `ContainerUpdateOptions`, `GetChangedHealthCheckConfiguration`, `GetChangedDeviceLimits`.
- **Dependencies:** `specgenutil.GetResources`, restart-policy parser, update API.
- **Integration role:** Reuses create-flag surface in `UpdateMode` to produce partial update payloads.
- **Risks:** Large flag surface increases risk of unintentional updates; correctness relies on `cmd.Flags().Changed` gating.

## `sources/virtualization-containers/podman/cmd/podman/containers/wait.go`
- **Purpose:** Waits for container condition(s) and prints exit codes.
- **Key symbols/config:** `waitOptions`, `waitInterval` parsing with ms fallback, `--condition`, `--exit-first-match`.
- **Dependencies:** wait API, duration parsing, batch error handling.
- **Integration role:** Synchronization primitive for scripts/orchestration.
- **Risks:** Interval parsing fallback can mask unit mistakes; mixed success/failure in batch requires caller to inspect output + exit status.

