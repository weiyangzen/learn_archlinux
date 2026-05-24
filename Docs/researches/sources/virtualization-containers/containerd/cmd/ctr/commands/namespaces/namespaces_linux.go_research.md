# Research: sources/virtualization-containers/containerd/cmd/ctr/commands/namespaces/namespaces_linux.go

Source group: `group-028335-87fb1a6d1577`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/cmd/ctr/commands/namespaces/namespaces.go`
- **Purpose**: Defines the `ctr namespaces` command group and subcommands (`create`, `list`, `remove`, `label`) for namespace lifecycle and metadata management.
- **Important symbols/configuration**:
  - `Command`: top-level CLI node (`namespaces`, aliases `namespace`, `ns`).
  - `createCommand`: parses `<name> [<key>=<value>]` via `commands.ObjectWithLabelArgs`, then `NamespaceService().Create`.
  - `setLabelsCommand`: iterates label map and calls `NamespaceService().SetLabel` per key; empty value semantics documented as “clear”.
  - `listCommand`: supports `--quiet/-q`; otherwise tabular output `NAME`, `LABELS`.
  - `removeCommand`: supports `--cgroup/-c`; deletes multiple targets with `Delete(ctx, target, opts...)`.
- **Dependencies**:
  - Internal: `cmd/ctr/commands` (`NewClient`, arg parsing helpers).
  - containerd APIs: `NamespaceService` methods (`Create`, `List`, `Labels`, `SetLabel`, `Delete`), `errdefs.IsNotFound`, `log`.
  - CLI/output: `urfave/cli/v2`, `tabwriter`, `fmt`, `sort`, `strings`.
- **Integration role**: CLI adapter layer between user flags/args and containerd namespace service calls; handles output formatting and partial error aggregation for batch delete.
- **Risks / edge cases**:
  - `remove`: `NotFound` is treated as non-fatal and still prints target, which can look like successful deletion.
  - `label`: per-key updates are non-transactional; partial application possible if one update fails mid-loop.
  - `list`: fetches labels per namespace (`Labels` call inside loop), potentially N+1 RPC overhead on large namespace counts.
  - Output ordering depends on backend list order; only label key/value strings are sorted.
- **Study notes**:
  - Good example of `ctr` command wiring pattern: parse args → create client/context → call service.
  - Error policy differs by command (`remove` aggregates/logs, others fail fast).

### `sources/virtualization-containers/containerd/cmd/ctr/commands/namespaces/namespaces_linux.go`
- **Purpose**: Linux-specific mapping of CLI delete flags to namespace deletion options.
- **Important symbols/configuration**:
  - `deleteOpts(*cli.Context) []namespaces.DeleteOpts`.
  - If `--cgroup` is set, appends `opts.WithNamespaceCgroupDeletion`.
- **Dependencies**:
  - `core/runtime/opts` for `WithNamespaceCgroupDeletion`.
  - `pkg/namespaces` for `DeleteOpts` type.
  - `urfave/cli/v2` for flag access.
- **Integration role**: Enables runtime cgroup cleanup behavior during namespace deletion on Linux only.
- **Risks / edge cases**:
  - Behavior behind `--cgroup` is platform-gated; users may expect same effect cross-platform.
- **Study notes**:
  - Platform split is handled via separate file, not runtime branching.

### `sources/virtualization-containers/containerd/cmd/ctr/commands/namespaces/namespaces_other.go`
- **Purpose**: Non-Linux implementation of `deleteOpts`.
- **Important symbols/configuration**:
  - Build tag `//go:build !linux`.
  - `deleteOpts` always returns `nil`.
- **Dependencies**:
  - `pkg/namespaces` for return type compatibility.
  - `urfave/cli/v2` for signature parity.
- **Integration role**: Keeps shared command code compiling on non-Linux while making `--cgroup` effectively no-op.
- **Risks / edge cases**:
  - Cross-platform UX mismatch: `remove --cgroup` flag exists in shared command definition, but contributes no delete option outside Linux.
- **Study notes**:
  - Clean compile-time OS specialization pattern: same function name/signature with build tags.

