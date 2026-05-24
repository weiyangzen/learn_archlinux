# Research: sources/virtualization-containers/containerd/cmd/ctr/commands/leases/leases.go

Source group: `group-028334-e5b261a2e2ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/cmd/ctr/commands/leases/leases.go`

### Purpose
Implements the `ctr leases` CLI command group for containerd, with subcommands to list, create, and delete leases via the containerd `LeasesService`.

### Important Symbols / Configuration
- `Command *cli.Command`
  - Top-level command: `leases`
  - Subcommands: `list`, `create`, `delete`
- `listCommand`
  - Args: optional filter expressions (`<filter>`)
  - Flag: `--quiet` / `-q` (prints only lease IDs)
  - Output: tabular `ID`, `CREATED AT`, `LABELS` when not quiet
- `createCommand`
  - Args: labels as `<key>=<value>`
  - Flags:
    - `--id`: explicit lease ID
    - `--expires` / `-x`: duration; default `24h`; `0` means no expiration
  - Uses `leases.WithLabels`, `leases.WithID`, `leases.WithExpiration`
- `deleteCommand`
  - Args: one or more lease IDs
  - Flag: `--sync`: applies `leases.SynchronousDelete` only on the final deletion in a multi-ID batch
  - Aliases: `del`, `remove`, `rm`

### Dependencies
- Internal:
  - `github.com/containerd/containerd/v2/cmd/ctr/commands` (`NewClient`)
  - `github.com/containerd/containerd/v2/core/leases` (types/options/service contract)
- External:
  - `github.com/urfave/cli/v2` (CLI framework)
- Stdlib:
  - formatting/output/time helpers (`fmt`, `os`, `sort`, `strings`, `tabwriter`, `time`)

### Integration Role
Acts as the user-facing lease lifecycle entrypoint in `ctr`. It translates CLI flags/args into `leases` API options and calls `List/Create/Delete` on the daemon-backed service. This is operationally important because leases control GC protection and cleanup behavior for containerd-managed resources.

### Risks / Edge Cases
- Label parsing in `create`: uses `strings.Cut(lstr, "=")` and ignores the boolean result; malformed input without `=` becomes key with empty value silently.
- `list --quiet` help text says “blob digest,” but actual output is lease ID (minor UX/documentation mismatch).
- Timestamps are shown in local time (`CreatedAt.Local()`), which may reduce cross-node/debug consistency vs UTC.
- `delete --sync` applies synchronous cleanup only on last ID; earlier IDs in same command may not be synchronously reclaimed immediately.

### Study Notes
- This file is thin orchestration logic; core lease semantics live in `core/leases` and backend service implementations.
- Good place to trace CLI behavior differences from API defaults (notably expiration default of 24h here).
- For deeper behavior (filters, sync delete effects, GC interaction), follow `LeasesService` implementation paths in containerd daemon code.

