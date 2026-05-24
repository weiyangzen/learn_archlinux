# Research: sources/virtualization-containers/podman/cmd/podman/pods/inspect.go

Source group: `group-034579-6573a236bd9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/cmd/podman/pods/clone.go`
- **Purpose:** Implements `podman pod clone`, cloning an existing pod (and containers) with optional rename/start/destroy behavior.
- **Important symbols/config:** `podCloneCommand`, global `podClone entities.PodCloneOptions`, `cloneFlags()`, `clone()`.
- **Dependencies:** Cobra CLI wiring; `common.DefineCreateFlags` for infra-related flags; engine call `registry.ContainerEngine().PodClone(...)`.
- **Integration role:** Reuses pod-create-style infra defaults for cloned infra/container options, then delegates actual clone semantics to domain engine.
- **Risks:** Global mutable `podClone` can carry state across invocations in long-lived processes/tests; partial success path prints created pod ID then returns error.
- **Study notes:** `shm-size` is manually copied only when flag is changed; per-container options are intentionally stubbed (`IsClone=true`, no container-specific flag surface yet).

## `sources/virtualization-containers/podman/cmd/podman/pods/create.go`
- **Purpose:** Implements `podman pod create` including infra-container setup, namespace sharing, labels, networking, replacement, and pod spec generation.
- **Important symbols/config:** `createOptions`, `infraOptions`, `share`, `shareParent`, `replace`, `create()`, `replacePod()`.
- **Dependencies:** `common`/`containers` init helpers, `specgen` + `specgenutil.FillOutSpecGen`, `entities.ToPodSpecGen`, `registry.ContainerEngine().PodCreate`, parsers/sysinfo/util packages.
- **Integration role:** Core pod-construction path: converts CLI flags to `entities.PodCreateOptions` + infra container spec, then serializes/mirrors spec fields into pod spec for engine API.
- **Risks:** CPU set normalization logic is nontrivial and may be edge-case prone; behavior divergence between infra/non-infra mode is large; heavy use of package globals increases coupling.
- **Study notes:** Uses package-level `json` (from `pod.go`) to marshal/unmarshal spec structs for field mapping; enforces key invariants (e.g., no port publish without infra, cgroup share-parent conflict checks).

## `sources/virtualization-containers/podman/cmd/podman/pods/exists.go`
- **Purpose:** Implements `podman pod exists` as an exit-code probe.
- **Important symbols/config:** `existsCommand`, `exists()`.
- **Dependencies:** `registry.ContainerEngine().PodExists(...)`, `registry.SetExitCode(1)`.
- **Integration role:** Shell-script-friendly existence check without output formatting complexity.
- **Risks:** No stdout feedback by design, so consumers must rely on exit code.
- **Study notes:** Clean minimal command; exact one arg required.

## `sources/virtualization-containers/podman/cmd/podman/pods/inspect.go`
- **Purpose:** Implements `podman pod inspect` with template/json formatting and `--latest`.
- **Important symbols/config:** `inspectCmd`, `inspectOpts *entities.InspectOptions`, `inspectExec()`.
- **Dependencies:** Shared inspect pipeline `cmd/podman/inspect.Inspect`, `common.AutocompleteFormat`, `validate.AddLatestFlag`.
- **Integration role:** Thin adapter that sets `inspectOpts.Type = common.PodType` then delegates to generic inspect executor.
- **Risks:** Depends on generic inspect behavior for arg validation and rendering nuances.
- **Study notes:** Default output format is `json`.

## `sources/virtualization-containers/podman/cmd/podman/pods/kill.go`
- **Purpose:** Implements `podman pod kill`, signaling all containers in selected pods.
- **Important symbols/config:** `killOpts entities.PodKillOptions` (`--all`, `--signal`, `--latest`), `kill()`.
- **Dependencies:** `validate.CheckAllLatestAndIDFile`, engine `PodKill`, aggregated error printer `utils.OutputErrors`.
- **Integration role:** Standard “bulk pod op” pattern: execute engine call, print successful IDs, aggregate per-item errors.
- **Risks:** Mixed-success runs return aggregated errors after partial output, which callers must handle carefully.
- **Study notes:** Valid-args completion constrained to running pods.

## `sources/virtualization-containers/podman/cmd/podman/pods/logs.go`
- **Purpose:** Implements `podman pod logs` with time filters, follow/tail/name/color options.
- **Important symbols/config:** `logsOptionsWrapper` (CLI-only `SinceRaw`/`UntilRaw`), `logsFlags()`, `logs()`.
- **Dependencies:** `util.ParseInputTime`, `registry.ContainerEngine().PodLogs`, `define.ErrInvalidArg`.
- **Integration role:** Separates CLI parsing concerns from API options; streams directly via `StdoutWriter`/`StderrWriter`.
- **Risks:** Remote mode requires `--container`; argument/latest rules are stricter and may surprise users; global options object may retain state in persistent contexts.
- **Study notes:** Hidden `--details` flag exists but is intentionally not surfaced.

## `sources/virtualization-containers/podman/cmd/podman/pods/pause.go`
- **Purpose:** Implements `podman pod pause`.
- **Important symbols/config:** `pauseOptions entities.PodPauseOptions`, `pause()`.
- **Dependencies:** `validate.CheckAllLatestAndIDFile`, engine `PodPause`, `utils.OutputErrors`.
- **Integration role:** Follows shared bulk-operation execution/printing/error pattern.
- **Risks:** Same partial-success semantics as other bulk commands.
- **Study notes:** Completion only suggests running pods.

## `sources/virtualization-containers/podman/cmd/podman/pods/pod.go`
- **Purpose:** Defines root `pod` command and package-wide shared config handles.
- **Important symbols/config:** `podCmd`, `json = registry.JSONLibrary()`, `containerConfig = registry.PodmanConfig().ContainersConfDefaultsRO`.
- **Dependencies:** Cobra + registry + validate.
- **Integration role:** Registration anchor for all pod subcommands; exposes shared JSON abstraction and container defaults used across files.
- **Risks:** Package globals increase implicit coupling across subcommands.
- **Study notes:** Root command uses `validate.SubCommandExists` to require a subcommand.

## `sources/virtualization-containers/podman/cmd/podman/pods/prune.go`
- **Purpose:** Implements `podman pod prune` with optional confirmation bypass.
- **Important symbols/config:** `pruneOptions entities.PodPruneOptions` (`--force`), `prune()`.
- **Dependencies:** stdin prompt via `bufio.Reader`, engine `PodPrune`, output helper `utils.PrintPodPruneResults`.
- **Integration role:** Destructive cleanup command with explicit interactive confirmation path.
- **Risks:** Interactive prompt logic inspects first char of input; UX/text path is simple but brittle if unusual stdin behavior occurs.
- **Study notes:** No-args command; description says “stopped/exited pods”.

## `sources/virtualization-containers/podman/cmd/podman/pods/ps.go`
- **Purpose:** Implements `podman pod ps`/`ls`/`list` with filters, sorting, quiet/json/template output, and extended columns.
- **Important symbols/config:** `psInput entities.PodPSOptions`, `inputFilters`, `noTrunc`, `ListPodReporter`, `sortPodPsOutput()`.
- **Dependencies:** `report` formatter package, engine `PodPs`, common label formatting, JSON marshaling via package `json`.
- **Integration role:** Primary read/list surface for pods; transforms domain reports into CLI-specific presentation helpers and sorting.
- **Risks:** Reporter methods truncate IDs by slicing first 12 chars (assumes IDs are long enough); filter parser requires strict `key=value`; global flag state can persist.
- **Study notes:** Default sort is `created` (newest first); custom headers mapped for both pod and container-related columns.

## `sources/virtualization-containers/podman/cmd/podman/pods/restart.go`
- **Purpose:** Implements `podman pod restart`.
- **Important symbols/config:** `restartOptions entities.PodRestartOptions`, `restart()`.
- **Dependencies:** shared validate helper + engine `PodRestart` + `utils.OutputErrors`.
- **Integration role:** Standard bulk lifecycle command.
- **Risks:** Partial successes can print IDs before returning errors.
- **Study notes:** Supports `--all` and `--latest` semantics via common validation flow.

## `sources/virtualization-containers/podman/cmd/podman/pods/rm.go`
- **Purpose:** Implements `podman pod rm`, including force/remove-all/ignore/id-file workflows and shared removal helper.
- **Important symbols/config:** `podRmOptionsWrapper` (`PodIDFiles` CLI-only), `rmOptions`, `rm()`, `removePods()`, `setExitCode()`.
- **Dependencies:** engine `PodRm`, `specgenutil.ReadPodIDFile`, validation helper, `define` error constants.
- **Integration role:** Central pod-removal logic reused by `create --replace` via `replacePod()` in `create.go`.
- **Risks:** Error handling mixes direct API error and per-response errors; string matching on error text (`ErrRemovingCtrs`, `ErrNoSuchPod`) adds fragility.
- **Study notes:** `--time` requires `--force`; `--force` implies `Ignore=true`; remote hides `--ignore`.

## `sources/virtualization-containers/podman/cmd/podman/pods/start.go`
- **Purpose:** Implements `podman pod start` with optional pod-id-file input.
- **Important symbols/config:** `podStartOptionsWrapper`, `startOptions`, `start()`.
- **Dependencies:** `specgenutil.ReadPodIDFiles`, engine `PodStart`, validate helper, `utils.OutputErrors`.
- **Integration role:** Bulk lifecycle start path; merges args + IDs read from files before engine call.
- **Risks:** Flag help text says “Restart all running pods” for `--all` (likely copy issue); mixed-success semantics.
- **Study notes:** On success prints `RawInput` rather than canonical ID.

## `sources/virtualization-containers/podman/cmd/podman/pods/stats.go`
- **Purpose:** Implements `podman pod stats` streaming or one-shot resource stats with json/default/template formats.
- **Important symbols/config:** `podStatsOptionsWrapper` (`Format`, `NoReset`, `NoStream`), `stats()`, `defaultTemplate()`, `userTemplate()`.
- **Dependencies:** engine `PodStats`, `entities.ValidatePodStatsOptions`, report formatter, package-level `json`.
- **Integration role:** Continuous polling loop (`sleep 1s`) + render abstraction; one of the few real-time pod subcommands.
- **Risks:** Infinite loop unless `--no-stream`; repeated screen clearing may be unfriendly in non-TTY contexts; per-iteration engine call cost.
- **Study notes:** JSON path bypasses templating and prints full report array each tick.

## `sources/virtualization-containers/podman/cmd/podman/pods/stop.go`
- **Purpose:** Implements `podman pod stop` with timeout, ignore, all, latest, and id-file input.
- **Important symbols/config:** `podStopOptionsWrapper` (`podIDFiles`, `timeoutCLI`, embedded `PodStopOptions` default `Timeout:-1`), `stop()`.
- **Dependencies:** `specgenutil.ReadPodIDFiles`, engine `PodStop`, validate helper, alias normalization.
- **Integration role:** Bulk lifecycle stop with CLI timeout mapped into API timeout only when flag set.
- **Risks:** `pod-id-file` help string says “Write the pod ID to the file” but command reads IDs; remote hides `--ignore`, changing behavior surface by mode.
- **Study notes:** Success output uses `RawInput`, preserving user-supplied identifier.

## `sources/virtualization-containers/podman/cmd/podman/pods/top.go`
- **Purpose:** Implements `podman pod top` process listing for containers in a pod.
- **Important symbols/config:** `topOptions entities.PodTopOptions`, hidden `--list-descriptors`, dynamic `topDescription` augmentation.
- **Dependencies:** `util.GetContainerPidInformationDescriptors`, engine `PodTop`, report writer.
- **Integration role:** Process introspection command; supports either explicit pod arg or `--latest`.
- **Risks:** Argument parsing is positional and permissive (`ArbitraryArgs`), so user mistakes can be subtle; descriptor discovery failure silently skips enriched help text.
- **Study notes:** If `--list-descriptors` set, command prints descriptor list and exits (used by completion).

## `sources/virtualization-containers/podman/cmd/podman/pods/unpause.go`
- **Purpose:** Implements `podman pod unpause`.
- **Important symbols/config:** `unpauseOptions entities.PodunpauseOptions`, `unpause()`.
- **Dependencies:** validate helper, engine `PodUnpause`, `utils.OutputErrors`.
- **Integration role:** Counterpart to `pause`, using the same bulk-operation print/error pattern.
- **Risks:** Type name `PodunpauseOptions` is oddly cased and could indicate legacy naming debt.
- **Study notes:** Completion function targets paused pods (`common.AutoCompletePodsPause`).

