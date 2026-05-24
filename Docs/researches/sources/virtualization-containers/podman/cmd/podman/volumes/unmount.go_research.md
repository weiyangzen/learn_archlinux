# Research: sources/virtualization-containers/podman/cmd/podman/volumes/unmount.go

Source group: `group-034587-d57536e247d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/cmd/podman/volumes/create.go`
- **Purpose:** Implements `podman volume create` CLI, maps flags/args into `entities.VolumeCreateOptions`, calls engine `VolumeCreate`, prints created volume ID/name.
- **Important symbols/config:**
  - `createCommand` (`cobra.Command`) with `Use: create [options] [NAME]`.
  - `createOpts` (engine-facing options) and `opts` (CLI staging: labels, opts, ignore, uid, gid).
  - Flags: `--driver/-d` (default `local`), `--label/-l`, `--opt/-o`, `--ignore`, `--uid`, `--gid`.
- **Dependencies:** `cobra`, `registry` command/engine wiring, `parse.GetAllLabels` (used both for labels and driver opts), `entities` domain API.
- **Integration role:** Frontend adapter from CLI to domain-layer volume creation; uses `registry.Commands` for subcommand registration under `volumeCmd`.
- **Risks/notes:**
  - `UID`/`GID` are pointer-set only when flag changed, preserving backend defaults.
  - `parse.GetAllLabels` for `--opt` implies `key=value` expectation; malformed options fail before engine call.

## `sources/virtualization-containers/podman/cmd/podman/volumes/exists.go`
- **Purpose:** Implements `podman volume exists VOLUME`; exits with code `0` if exists, `1` otherwise.
- **Important symbols/config:** `volumeExistsCommand`; `volumeExists` handler sets `registry.SetExitCode(1)` when `response.Value` is false.
- **Dependencies:** `common.AutocompleteVolumes`, `registry.ContainerEngine().VolumeExists`.
- **Integration role:** Lightweight existence probe command, intended for scripting/condition checks.
- **Risks/notes:** Non-existence is signaled via exit code, not error; callers must inspect exit status.

## `sources/virtualization-containers/podman/cmd/podman/volumes/export.go`
- **Purpose:** Implements `podman volume export` to stream volume contents as tar to file or stdout.
- **Important symbols/config:**
  - `targetPath` from `--output/-o`.
  - `exportOpts := entities.VolumeExportOptions{Output: ...}`.
  - Terminal guard: refuses writing tar stream directly to tty when no `--output`.
- **Dependencies:** `os` file creation, `term.IsTerminal`, `registry.ContainerEngine().VolumeExport`.
- **Integration role:** CLI I/O mediation for backend export API.
- **Risks/notes:**
  - Uses `os.Create`, so existing target file is truncated.
  - Explicit error if `--output` flag is set but empty string remains.

## `sources/virtualization-containers/podman/cmd/podman/volumes/import.go`
- **Purpose:** Implements `podman volume import VOLUME SOURCE`, ingesting tar stream from file or stdin (`-`).
- **Important symbols/config:**
  - `importVol` builds `entities.VolumeImportOptions{Input}`.
  - `parse.ValidateFileName` used before `os.Open` for non-stdin input.
- **Dependencies:** `os`, `parse`, `registry.ContainerEngine().VolumeImport`.
- **Integration role:** Input stream setup/validation wrapper for domain import operation.
- **Risks/notes:** Correctly defers file close; stdin path avoids filename validation.

## `sources/virtualization-containers/podman/cmd/podman/volumes/inspect.go`
- **Purpose:** Implements `podman volume inspect` with optional `--all` and formatting.
- **Important symbols/config:**
  - `inspectOpts *entities.InspectOptions`.
  - Flags: `--all/-a`, `--format/-f` default `json`.
  - Validation enforces either `--all` or explicit names.
- **Dependencies:** shared inspect subsystem `inspect.Inspect`, `common.AutocompleteFormat`, `define.InspectVolumeData`.
- **Integration role:** Reuses generic inspect pipeline by setting `inspectOpts.Type = common.VolumeType`.
- **Risks/notes:** Mutual exclusivity logic is local and explicit; prevents ambiguous requests.

## `sources/virtualization-containers/podman/cmd/podman/volumes/list.go`
- **Purpose:** Implements `podman volume ls`/`list` with filtering, templating, quiet mode, and JSON output.
- **Important symbols/config:**
  - `cliOpts` (`Filter`, `Format`, `Quiet`) vs `lsOpts` (`entities.VolumeListOptions`).
  - Flags: `--filter/-f`, `--format`, `--noheading/-n`, `--quiet/-q`.
  - Default template: `{{range .}}{{.Driver}}\t{{.Name}}\n{{end -}}`.
  - `volumeReporter.Labels()` normalizes label rendering.
- **Dependencies:** `report` package for templated tabular output, `parse.FilterArgumentsIntoFilters`, `registry.ContainerEngine().VolumeList`, package-level `json` from `volume.go`.
- **Integration role:** Main user-facing listing/formatting surface for volume metadata.
- **Risks/notes:**
  - Rejects `--quiet` with explicit `--format`.
  - Header behavior depends on parsed report mode and `--noheading`.
  - JSON detection via `report.IsJSON(cliOpts.Format)` makes `--format json` a mode switch.

## `sources/virtualization-containers/podman/cmd/podman/volumes/mount.go`
- **Purpose:** Implements `podman volume mount NAME`; mounts and prints mount path.
- **Important symbols/config:**
  - Command annotations require unshare/parent namespace and ABI mode.
  - Handler aggregates per-item errors via `utils.OutputErrors`.
- **Dependencies:** `registry.ContainerEngine().VolumeMount`, `utils.OutputErrors`.
- **Integration role:** CLI endpoint for low-level mount workflow, possibly needed for host-side inspection/debugging.
- **Risks/notes:** Supports per-report partial success handling (prints successful paths even with some failures).

## `sources/virtualization-containers/podman/cmd/podman/volumes/prune.go`
- **Purpose:** Implements `podman volume prune` with filters, `--all`, confirmation prompt, and `--dry-run`.
- **Important symbols/config:**
  - Flags: `--filter`, `--force/-f`, `--all/-a`, `--dry-run`.
  - `pruneOptions.Filters` parsed via `parse.FilterArgumentsIntoFilters`.
  - Docker-compat behavior: `--all` translated to filter `all=true`.
  - `getIntersection` computes candidate set intersections.
- **Dependencies:** `registry.ContainerEngine()` for `VolumeList` and `VolumePrune`, `utils.PrintVolumePruneResults`.
- **Integration role:** Safety-gated cleanup command; combines listing logic and prune execution.
- **Risks/notes:**
  - Explicitly disallows `--all` with `--filter all` and `--force` with `--dry-run`.
  - Confirmation preview computes actual candidate names using multiple filtered `VolumeList` calls.
  - Filter key `"all"` removed from list options since list API does not support it.

## `sources/virtualization-containers/podman/cmd/podman/volumes/reload.go`
- **Purpose:** Implements `podman volume reload` to resync plugin-backed volumes into libpod DB.
- **Important symbols/config:**
  - `reload` calls `VolumeReload`, prints `Added:` / `Removed:` groups.
  - Plugin errors are collected and printed through `utils.OutputErrors`.
- **Dependencies:** `registry.ContainerEngine().VolumeReload`, `utils.OutputErrors`.
- **Integration role:** Admin/repair command for plugin volume state consistency.
- **Risks/notes:** Reports partial failures without suppressing successful add/remove reporting.

## `sources/virtualization-containers/podman/cmd/podman/volumes/rm.go`
- **Purpose:** Implements `podman volume rm`/`remove`, including `--all`, `--force`, and stop timeout handling.
- **Important symbols/config:**
  - `rmOptions entities.VolumeRmOptions`, `stopTimeout` default from `containerConfig.Engine.StopTimeout`.
  - Validation: either names or `--all`, not both/neither.
  - `--time/-t` only allowed with `--force`, sets `rmOptions.Timeout`.
  - Exit-code mapping in `setExitCode`: not found -> 1, in-use -> 2.
- **Dependencies:** `define` error constants, `registry.ContainerEngine().VolumeRm`, `utils.OutputErrors`.
- **Integration role:** Destructive volume removal frontend with script-friendly exit semantics.
- **Risks/notes:**
  - In force mode, missing volumes are treated as non-fatal (global and per-item).
  - Uses both `errors.Is` and string containment to match engine error surfaces.

## `sources/virtualization-containers/podman/cmd/podman/volumes/unmount.go`
- **Purpose:** Implements `podman volume unmount NAME`; unmounts and prints resulting volume ID.
- **Important symbols/config:** ABI-mode annotation; per-report success/error handling via `utils.OutputErrors`.
- **Dependencies:** `registry.ContainerEngine().VolumeUnmount`, `common.AutocompleteVolumes`.
- **Integration role:** Counterpart to `mount`, exposing explicit unmount lifecycle control.
- **Risks/notes:** Partial success semantics mirror `mount` behavior.

## `sources/virtualization-containers/podman/cmd/podman/volumes/volume.go`
- **Purpose:** Defines top-level `podman volume` command and shared package globals.
- **Important symbols/config:**
  - `volumeCmd` root for all subcommands, with `validate.SubCommandExists`.
  - `json = registry.JSONLibrary()` shared JSON marshal library instance.
  - `containerConfig = registry.PodmanConfig().ContainersConfDefaultsRO` used by subcommands (e.g., rm timeout default).
- **Dependencies:** `cobra`, `registry`, `validate`.
- **Integration role:** Registration anchor and shared dependency injection point for volume command package.
- **Risks/notes:** Package-level globals couple subcommands to registry-provided runtime config and JSON implementation.

