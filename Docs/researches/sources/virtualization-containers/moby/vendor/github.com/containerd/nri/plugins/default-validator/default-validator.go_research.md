# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/nri/plugins/default-validator/default-validator.go

Source group: `group-033234-4266337ff337`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/plugins/default-validator/default-validator.go`

**Purpose**
- Implements the NRI default validation logic for container adjustments before they are accepted.
- Enforces policy gates around sensitive mutations (OCI hooks, seccomp, namespaces, sysctls) and required plugin presence.

**Important symbols / configuration**
- `DefaultValidatorConfig`: central policy struct with toggles:
  - `Enable`
  - `RejectOCIHookAdjustment`
  - `RejectRuntimeDefaultSeccompAdjustment`
  - `RejectUnconfinedSeccompAdjustment`
  - `RejectCustomSeccompAdjustment`
  - `RejectNamespaceAdjustment`
  - `RejectSysctlAdjustment`
  - `RequiredPlugins`
  - `TolerateMissingAnnotation`
- `DefaultValidator`: holds active config (`cfg`) and exposes `SetConfig`.
- `ErrValidation`: sentinel error wrapped for policy rejections.
- `ValidateContainerAdjustment(...)`: orchestrates checks in fixed order:
  1. OCI hooks
  2. Seccomp policy
  3. Namespaces
  4. Required plugins
  5. Sysctl
- `RequiredPlugins` constant aliases `plugin.RequiredPluginsAnnotation` for pod/container annotation-driven required plugin extension.

**Dependencies**
- `github.com/containerd/nri/pkg/api`: request types, security profile enums.
- `github.com/containerd/nri/pkg/plugin`: annotation resolution and required-plugins annotation key.
- `github.com/containerd/nri/pkg/log`: debug/error logging.
- `gopkg.in/yaml.v3`: parses annotation value for extra required plugins (YAML list).
- Stdlib: `errors`, `fmt`, `slices`, `strconv`, `strings`, `context`.

**Integration role**
- Sits in the NRI plugin validation path and rejects unsafe or policy-disallowed adjustments from other plugins.
- Uses ownership metadata (`req.Owners.*Owner`) to attribute attempted adjustments to specific plugins in error messages.
- Supports cluster/operator policy plus per-pod/container overrides through effective annotations.

**Risks / edge cases**
- Required-plugin annotation parsing uses YAML; malformed annotation values hard-fail validation.
- `TolerateMissingAnnotation` boolean parsing (`strconv.ParseBool`) also hard-fails on invalid values.
- `validateSysctl` may list duplicate owner names if one plugin changes multiple keys (message noise, not functional failure).
- `SetConfig` replaces full config without synchronization; concurrent reconfiguration safety depends on caller context.
- `Reject*` checks are no-ops when `req.Adjust == nil` (or Linux nil for sysctl), so behavior relies on upstream request construction.

**Study notes**
- This file is policy enforcement only; it does not perform the adjustments itself.
- Annotation flow is important: global required plugins + annotation-required plugins, with optional tolerance short-circuit.
- Error style consistently wraps `ErrValidation`, which likely allows upstream classification of “policy reject” vs transport/runtime errors.

