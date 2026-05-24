# Research: sources/virtualization-containers/containerd/cmd/ctr/commands/oci/oci.go

Source group: `group-028336-90696aa75af6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/cmd/ctr/commands/oci/oci.go`

### Purpose
Defines the `ctr oci` command group and currently implements `ctr oci spec`, which prints a default OCI runtime spec (JSON), optionally for a user-specified platform.

### Important symbols / configuration
- `Command` (`*cli.Command`)
  - Parent command: `oci`
  - Usage: `"OCI tools"`
  - Registers subcommands (currently only `defaultSpecCommand`).
- `defaultSpecCommand` (`*cli.Command`)
  - Name: `spec`
  - Flag: `--platform`
    - Example values shown: `linux/arm64`, `windows/amd64`
    - If unset, defaults via `platforms.DefaultString()`.
  - `Action` flow:
    1. Build app context via `commands.AppContext`.
    2. Resolve platform (flag override or default).
    3. Call `oci.GenerateSpecWithPlatform(ctx, nil, platform, &containers.Container{})`.
    4. Print JSON via `commands.PrintAsJSON(spec)`.

### Dependencies
- CLI framework: `github.com/urfave/cli/v2`
- ctr command helpers: `cmd/ctr/commands` (`AppContext`, `PrintAsJSON`)
- OCI spec generation: `pkg/oci` (`GenerateSpecWithPlatform`)
- Container model: `core/containers` (`containers.Container{}`)
- Platform defaults/parsing string conventions: `github.com/containerd/platforms`
- Standard error wrapping: `fmt.Errorf(... %w ...)`

### Integration role
This file is the entrypoint for OCI-related functionality in `ctr` and serves as a thin adapter between CLI input (`--platform`) and containerd’s OCI spec generator. It exposes a user-facing inspection/debug utility rather than container lifecycle behavior.

### Risks / caveats
- Platform string validity is not pre-validated here; errors are deferred to spec generation.
- Uses an empty `containers.Container{}` and `nil` client/context object for generation call, so output is “default-like” and may not reflect real container runtime customizations.
- Output format stability depends on upstream `pkg/oci` defaults, which may change across versions.

### Study notes
- Good file to map CLI wiring patterns in `ctr`: command registration, context lifecycle, JSON output conventions.
- Follow-up reading targets for deeper behavior:
  - `pkg/oci` implementation of `GenerateSpecWithPlatform`
  - other `ctr` subcommand files for shared flag/printing patterns
  - platform handling behavior in `platforms` package

