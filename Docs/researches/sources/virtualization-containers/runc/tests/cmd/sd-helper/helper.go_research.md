# Research: sources/virtualization-containers/runc/tests/cmd/sd-helper/helper.go

Source group: `group-037060-f3bd282773bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/tests/cmd/sd-helper/helper.go`

### Purpose
`sd-helper` is a minimal CLI used by `runc` integration tests to interact with `systemd` via the OCI cgroups library. It supports only two operations on transient slice units: start and stop.

### Important Symbols / Configuration
- `usage()`: Prints CLI usage and exits with code `1`.
- Flags:
  - `-debug`: enables `logrus` debug logging.
  - `-parent`: sets systemd parent unit for the target slice.
- `main()`:
  - Hard-gates execution on `systemd.IsRunningSystemd()`.
  - Requires exactly 2 positional args: `{start|stop} <name>`.
  - Dispatches to `unitCommand`.
- `newManager(config *cgroups.Cgroup)`:
  - Chooses manager by cgroup mode:
  - v2 unified: `systemd.NewUnifiedManager(config, "")`
  - legacy: `systemd.NewLegacyManager(config, nil)`
- `unitCommand(cmd, name, parent string)`:
  - Builds minimal `cgroups.Cgroup` (`Name`, `Parent`, empty `Resources`).
  - `start` => `pm.Apply(-1)` (creates/applies unit without attaching a specific pid).
  - `stop` => `pm.Destroy()`.
  - Unknown command returns explicit error.

### Dependencies
- Stdlib: `flag`, `fmt`, `os`.
- Logging: `github.com/sirupsen/logrus`.
- OCI cgroups:
  - `github.com/opencontainers/cgroups`
  - `github.com/opencontainers/cgroups/systemd`

### Integration Role
This helper isolates systemd unit lifecycle interactions for tests, avoiding direct test-side coupling to cgroup manager setup logic and cgroup v1/v2 branching. It acts as a small, test-scoped bridge process.

### Risks / Edge Cases
- Hard failure when systemd is not active (not usable in non-systemd CI environments).
- Strict arg count; no subcommand extensibility beyond start/stop.
- `usage()` exits `1` even for help-like flows.
- `Apply(-1)` semantics depend on underlying manager behavior; could vary with cgroup/systemd environment.
- Empty `Resources` means no resource policy coverage in this helper path.

### Study Notes
- Compare how integration tests invoke this binary to infer expected unit names and parent hierarchy.
- If debugging test flakiness, inspect manager behavior differences between unified and legacy modes.
- Review OCI cgroups systemd manager implementations for `Apply(-1)` and `Destroy()` to understand lifecycle guarantees and cleanup timing.

