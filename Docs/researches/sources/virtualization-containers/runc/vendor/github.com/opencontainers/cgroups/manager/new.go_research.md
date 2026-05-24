# Research: sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/manager/new.go

Source group: `group-037119-a6099c5aef76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/cgroups/manager/new.go`

### Purpose
Factory for selecting the correct cgroup manager implementation at runtime based on:
- Host cgroup mode (`v1` vs unified `v2`)
- Requested management style (`config.Systemd` vs direct fs manager)
- Optional precomputed cgroup paths (`NewWithPaths`)

### Important Symbols / Configuration
- `New(config *cgroups.Cgroup)`: thin wrapper calling `NewWithPaths(config, nil)`.
- `NewWithPaths(config, paths)`: core selector/validator.
- `getUnifiedPath(paths)`: validates/parses v2 path map shape.
- `config.Systemd`: critical switch deciding systemd-backed manager vs filesystem-backed manager.
- `paths` contract:
  - v1: map of subsystem/controller name -> absolute cgroup path.
  - v2: only `""` key allowed -> unified absolute path (or empty).

### Dependencies
- `github.com/opencontainers/cgroups`: config types and mode detection (`IsCgroup2UnifiedMode`).
- `.../fs`: v1 filesystem manager (`fs.NewManager`).
- `.../fs2`: v2 filesystem manager (`fs2.NewManager`).
- `.../systemd`: systemd-backed managers and runtime check (`IsRunningSystemd`, `NewLegacyManager`, `NewUnifiedManager`).
- stdlib: `errors`, `fmt`, `filepath` for validation and wrapped error reporting.

### Integration Role
This is the entry point that normalizes environment + config into a concrete `cgroups.Manager` used by higher-level runtime/container creation code. It encapsulates version branching so callers do not need cgroup-version-specific logic.

### Risks / Edge Cases
- `config == nil` hard-fails immediately.
- `config.Systemd=true` fails on non-systemd hosts, preventing accidental invalid manager creation.
- In unified mode, malformed `paths` map (more than one key, non-clean/non-absolute non-empty path) fails with explicit error.
- Silent behavior to note: empty unified path is allowed, implying downstream manager may resolve defaults.
- Behavior depends on live host detection (`IsCgroup2UnifiedMode`, `IsRunningSystemd`), so tests need environment control/mocking.

### Study Notes
- Key design pattern: runtime factory + strict input validation before backend selection.
- `getUnifiedPath` exists to bridge historical v1-style per-subsystem path maps to v2 single-path semantics.
- Error messages are wrapped with context (`manager.NewWithPaths: ...`), useful for diagnosing incorrect caller-provided path maps.

