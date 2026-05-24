# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/plugins/default-validator/default-validator.go

Source group: `group-028787-659ef5b6703a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/plugins/default-validator/default-validator.go`

**Purpose**
- Implements the NRI “default validator” logic that can reject container adjustments based on security/policy rules.
- Central entrypoint is `ValidateContainerAdjustment`, which runs a fixed sequence of checks and returns early on first violation.

**Important symbols / configuration**
- `DefaultValidatorConfig`: policy toggles and required-plugin controls.
- Security toggles:
  - `RejectOCIHookAdjustment`
  - `RejectRuntimeDefaultSeccompAdjustment`
  - `RejectUnconfinedSeccompAdjustment`
  - `RejectCustomSeccompAdjustment`
  - `RejectNamespaceAdjustment`
  - `RejectSysctlAdjustment`
- Availability controls:
  - `RequiredPlugins []string` (global required plugin IDs)
  - `TolerateMissingAnnotation` (annotation key to bypass required-plugin failures per workload)
- `RequiredPlugins` const aliases `plugin.RequiredPluginsAnnotation` (per-pod/container extra required plugins).
- `ErrValidation`: sentinel wrapped into rejection errors.

**Dependencies**
- NRI APIs: `github.com/containerd/nri/pkg/api`, `.../plugin`, `.../log`.
- YAML parsing: `gopkg.in/yaml.v3` for annotation-provided required plugin lists.
- Stdlib: `slices` clone, `strconv.ParseBool`, string formatting/joining.

**Integration role**
- Sits in NRI plugin validation flow; evaluates ownership metadata (`req.Owners.*Owner(...)`) to attribute who changed hooks/seccomp/namespaces/sysctls.
- Combines static config + dynamic annotations (`GetEffectiveAnnotation`) + runtime plugin map (`req.GetPluginMap()`) to enforce “must-have plugin” guarantees.

**Risks / behavioral edge cases**
- Validation is fail-fast: later checks are skipped once one error is hit.
- Annotation parse failures are hard errors (invalid bool or invalid YAML list blocks container validation).
- Required plugin list is appended, not deduplicated; error text may repeat names.
- Namespace offender string order is map-iteration dependent (non-deterministic message order).
- Sysctl offender list can contain duplicate plugin names when same plugin owns multiple keys.
- Global `RequiredPlugins` can block startup broadly (explicitly warned in comments for static pods).

**Study notes**
- Check order is: OCI hooks -> seccomp -> namespaces -> required plugins -> sysctl.
- Most checks no-op when `req.Adjust == nil`; sysctl also requires `req.Adjust.Linux != nil`.
- Seccomp handling distinguishes `UNCONFINED`, `RUNTIME_DEFAULT`, `LOCALHOST`; each gate is independently configurable.
- Required plugins can be extended via annotation and bypassed via configurable tolerate-missing annotation.

