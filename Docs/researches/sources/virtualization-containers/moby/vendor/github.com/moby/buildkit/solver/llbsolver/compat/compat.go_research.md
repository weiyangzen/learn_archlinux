# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/compat/compat.go

Source group: `group-033617-26d51ce5f01a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/compat/compat.go`

### Purpose
Defines and validates BuildKit LLB solver compatibility-version values, including:
- Named constants for supported protocol/behavior generations.
- A job value key used to propagate selected compatibility version through solver job metadata.
- Helper functions to expose supported versions safely and validate incoming version numbers with actionable error messages.

### Important Symbols / Configuration
- `CompatibilityVersion013 = 10`
- `CompatibilityVersion015 = 20`
- `CompatibilityVersionCurrent = CompatibilityVersion015`
- `JobValueKey = "llb.compatibilityversion"`  
  Used with solver `Job.SetValue/EachValue` (per comment) to attach/read compatibility version.
- `supportedCompatibilityVersions = []int{10, 20}`  
  Canonical allowlist for validation.
- `SupportedCompatibilityVersions()`  
  Returns a cloned slice via `slices.Clone` to avoid caller mutation of internal state.
- `ValidateCompatibilityVersion(version int) error`
  - Accepts if in allowlist.
  - If `version > current`, returns upgrade guidance (“upgrade buildkit…”).
  - Otherwise returns generic unsupported-version error listing supported values.

### Dependencies
- Stdlib: `slices` (`Clone`, `Contains`) for safe list handling and membership checks.
- External: `github.com/pkg/errors` for formatted error creation.

### Integration Role
Acts as a compatibility gate shared by solver/job code paths that parse or receive compatibility-version values. It centralizes:
- What versions are currently valid.
- How version metadata is keyed in job context.
- Error messaging policy for “too new” vs “unknown/old” versions.

### Risks / Edge Cases
- Manual sync risk: adding a new compatibility version requires updating constants, `CompatibilityVersionCurrent`, and `supportedCompatibilityVersions`.
- Numeric abstraction risk: version IDs (`10`, `20`) are opaque; incorrect mapping could be introduced if not consistently documented elsewhere.
- Vendored code drift: as this is under `vendor/`, upstream changes may diverge from local expectations.

### Study Notes
- This file is intentionally small and policy-focused: no parsing or storage logic, only constants + validation contract.
- Error wording encodes upgrade semantics: “higher than current” is treated differently from other unsupported values.
- The defensive `Clone` pattern suggests callers may iterate/format supported versions and should not mutate shared state.

