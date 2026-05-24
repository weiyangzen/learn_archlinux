# Research: sources/virtualization-containers/podman/cmd/podman/diff/diff.go

Source group: `group-034567-4f1bd66a471b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/cmd/podman/diff/diff.go`

### Purpose
Implements Podman CLI-side diff behavior: it invokes engine diff, then renders filesystem change output either as plain text rows or structured JSON. It also validates argument/`--latest` usage for container diff commands.

### Important Symbols / Configuration
- `Diff(cmd, args, options entities.DiffOptions) error`
  - Entry point: calls `registry.ContainerEngine().Diff(...)`.
  - Output mode logic:
    - JSON if `report.IsJSON(options.Format)`.
    - Table/line output if `options.Format == ""`.
    - Any other format is rejected with explicit error.
- `ChangesReportJSON`
  - Output schema with grouped paths:
    - `changed`, `added`, `deleted`.
- `changesToJSON(diffs *entities.DiffReport) error`
  - Maps `archive.ChangeAdd/Delete/Modify` to JSON buckets.
  - Fails on unknown change kind.
  - Encodes to `os.Stdout` with indentation.
- `changesToTable(diffs *entities.DiffReport) error`
  - Prints each diff row via `row.String()`.
- `ValidateContainerDiffArgs(cmd, args) error`
  - Enforces argument constraints with `--latest`:
    - args and `--latest` are mutually exclusive.
    - requires either container arg(s) or `--latest`.
    - remote mode disallows `--latest` fallback message and requires explicit name/id.

### Dependencies
- CLI and flag plumbing: `github.com/spf13/cobra`.
- Output format detection: `go.podman.io/common/pkg/report`.
- Engine/context wiring: `.../cmd/podman/registry`.
- Diff input/output types: `.../pkg/domain/entities`.
- Change-kind constants: `go.podman.io/storage/pkg/archive`.
- Uses `os.Stdout` directly for rendering.

### Integration Role
This file is a command-layer adapter between Podman command parsing and backend diff engine results. It does not compute diffs itself; it controls:
1. invocation contract (`args`, `DiffOptions`),
2. user-facing output format policy,
3. user input validation for UX and remote/local behavior differences.

### Risks / Edge Cases
- Strict format policy: only empty or JSON format accepted; custom templates are intentionally blocked.
- Unknown change kind returns hard error (defensive, but could break if backend adds new kind without CLI update).
- `ValidateContainerDiffArgs` ignores potential error from `GetBool("latest")` (`given, _ := ...`), assuming flag exists.
- JSON indentation uses five spaces; unusual but harmless.
- Writes directly to stdout, which may complicate testing unless output is captured.

### Study Notes
- Compare with other Podman subcommands to see if format handling pattern is standardized (`report.IsJSON` + format guard).
- Track where `entities.DiffOptions.Format` is set (likely command flag wiring) to understand UX constraints.
- Review backend `DiffReport.Changes` and `row.String()` format to know exact table output contract.

