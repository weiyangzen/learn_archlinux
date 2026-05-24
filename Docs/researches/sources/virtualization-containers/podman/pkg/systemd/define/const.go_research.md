# Research: sources/virtualization-containers/podman/pkg/systemd/define/const.go

Source group: `group-034780-be6a69c0c6e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/pkg/systemd/define/const.go`

### Purpose
Defines canonical systemd-related constants for Podman unit generation, so other packages use one shared source for restart defaults, environment marker naming, and valid restart policy values.

### Important symbols / configuration
- `DefaultRestartPolicy = "on-failure"`
  - Baseline restart behavior for generated systemd unit files.
- `EnvVariable = "PODMAN_SYSTEMD_UNIT"`
  - Environment variable injected into generated units; carries the unit’s unique name.
- `RestartPolicies = []string{...}`
  - Allowlist of accepted systemd restart policies:
  - `no`, `on-success`, `on-failure`, `on-abnormal`, `on-watchdog`, `on-abort`, `always`.

### Dependencies
- No external imports; pure constant/variable definitions.
- Semantically coupled to systemd’s `Restart=` directive vocabulary.

### Integration role
- Acts as a low-level definition module consumed by unit-file generation and validation code.
- Supports consistent behavior across generation paths (default fallback + centralized policy validation).

### Risks
- `RestartPolicies` is a mutable `var` slice, so accidental runtime mutation by other packages could alter validation behavior.
- Drift risk if systemd adds/changes restart options and this list is not updated.
- `DefaultRestartPolicy` must stay aligned with product expectations; changing it has broad behavioral impact for generated units.

### Study notes
- Trace all references to `DefaultRestartPolicy` to see where fallback logic is applied.
- Check where `RestartPolicies` is enforced (CLI parsing, API validation, generator paths) for consistent rejection behavior.
- Confirm how `EnvVariable` is consumed at runtime (debugging, lifecycle hooks, introspection).

