# Research: sources/virtualization-containers/containerd/cmd/ctr/app/main_unix.go

Source group: `group-028325-e9655fad5fdf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/cmd/ctr/app/main.go`

**Purpose**
- Defines the core `ctr` CLI application (`New() *cli.App`) and global CLI behavior for startup, flags, command registration, and pre-run logging setup.
- Central entry point wiring for containerd administrative/debug subcommands.

**Important symbols / configuration**
- `var extraCmds = []*cli.Command{}`: extension hook populated by platform-specific files.
- `init()`:
  - Silences gRPC internal logs via `grpclog.SetLoggerV2(...io.Discard...)`.
  - Overrides `cli.VersionPrinter`.
  - Replaces default `--version/-v` and `--help/-h` flag descriptions/casing.
- `New()`:
  - App metadata: `Name=ctr`, `Version=version.Version`, unsupported/stability warning in `Description`.
  - CLI settings: `DisableSliceFlagSeparator=true`, `EnableBashCompletion=true`.
  - Global flags:
    - `--debug`
    - `--address/-a` (default `defaults.DefaultAddress`, env `CONTAINERD_ADDRESS`)
    - `--timeout`
    - `--connect-timeout`
    - `--namespace/-n` (default `namespaces.Default`, env `CONTAINERD_NAMESPACE` via `namespaces.NamespaceEnvVar`)
  - Command list includes plugins, version, containers, content, events, images, leases, namespaces, pprof, run, snapshots, tasks, install, oci, sandboxes, info, deprecations, plus `extraCmds`.
  - `app.Before`: if `--debug`, calls `log.SetLevel("debug")`.

**Dependencies**
- Framework/logging: `github.com/urfave/cli/v2`, `github.com/containerd/log`, `google.golang.org/grpc/grpclog`.
- Containerd internals: command packages under `cmd/ctr/commands/...`, plus `defaults`, `namespaces`, `version`.

**Integration role**
- Acts as composition root for `ctr`: all command modules are mounted here, and global runtime knobs (address/namespace/timeouts/debug) are exposed consistently.
- The `extraCmds` pattern enables build-tag/platform-specific command injection without duplicating app wiring.

**Risks / caveats**
- gRPC log discard can hide useful diagnostics during transport/debug issues.
- `ctr` explicitly declares unstable UX/API semantics; automation built on exact command behavior may break across releases.
- Global debug flag only adjusts containerd log level via `log.SetLevel`; command modules may have additional logging behaviors not governed here.

**Study notes**
- For behavior tracing, start here to map command surface area, then drill into specific command packages.
- Check where `--timeout` / `--connect-timeout` are consumed; this file defines flags but does not implement timeout semantics directly.
- Platform differences are likely in sibling files modifying `extraCmds` (e.g., Unix shim command).

---

## `sources/virtualization-containers/containerd/cmd/ctr/app/main_unix.go`

**Purpose**
- Unix-only augmentation of the `ctr` command set.

**Important symbols / configuration**
- Build tag: `//go:build !windows` restricts this file to non-Windows builds.
- `init()` appends `shim.Command` into shared `extraCmds`.

**Dependencies**
- `github.com/containerd/containerd/v2/cmd/ctr/commands/shim`.

**Integration role**
- Uses the cross-file `extraCmds` extension hook from `main.go` to add shim-related CLI functionality only on Unix-like targets.
- Keeps platform-specific command wiring isolated from common app construction.

**Risks / caveats**
- Command availability differs by OS; scripts/docs assuming `shim` exists may fail on Windows.
- Relies on init-time mutation of shared package state (`extraCmds`), which is simple here but can become harder to reason about if many files append conditionally.

**Study notes**
- Compare with any Windows-specific app files to understand full command matrix by platform.
- Follow `commands/shim` to determine operational impact and required runtime privileges/environment.

