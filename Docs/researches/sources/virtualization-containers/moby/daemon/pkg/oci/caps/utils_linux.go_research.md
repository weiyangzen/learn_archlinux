# Research: sources/virtualization-containers/moby/daemon/pkg/oci/caps/utils_linux.go

Source group: `group-032629-656e64a2e998`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/pkg/oci/caps/defaults.go`
- **Purpose**: Defines Docker/Moby’s baseline Linux capability set for containers (`DefaultCapabilities()`).
- **Important symbols/config**:
  - `DefaultCapabilities() []string`: hard-coded default list (e.g., `CAP_CHOWN`, `CAP_NET_RAW`, `CAP_SYS_CHROOT`, `CAP_AUDIT_WRITE`).
- **Dependencies**: none beyond Go stdlib language constructs.
- **Integration role**: Serves as the “basic” input for later mutation in `TweakCapabilities` (add/drop/privileged paths).
- **Risks**:
  - Static list may drift from security best practices or kernel/runtime behavior over time.
  - Inclusion of sensitive caps (like `CAP_NET_RAW`) has security implications if defaults are too permissive for some deployments.
- **Study notes**:
  - Compare this baseline against Docker engine defaults across versions and orchestrator overrides.
  - Track rationale for each default cap in threat-model terms.

---

### `sources/virtualization-containers/moby/daemon/pkg/oci/caps/utils.go`
- **Purpose**: Capability normalization/validation and capability-set transformation logic.
- **Important symbols/config**:
  - Globals: `allCaps`, `knownCaps` (map of capability name -> availability marker pointer; `nil` means known but unavailable).
  - `GetAllCapabilities()`: returns environment-available caps.
  - `knownCapabilities()`: internal accessor for validation map.
  - `NormalizeLegacyCapabilities(caps []string)`: uppercases, adds `CAP_` prefix, allows magic `"ALL"`, validates existence/availability.
  - `TweakCapabilities(basics, adds, drops []string, privileged bool)`: applies add/drop semantics; privileged path returns all available capabilities.
  - `const allCapabilities = "ALL"`.
- **Dependencies**:
  - Stdlib: `fmt`, `strings`, `slices`.
  - Moby: `github.com/moby/moby/v2/errdefs` for `InvalidParameter`.
- **Integration role**:
  - Central policy layer between user-facing CapAdd/CapDrop inputs and runtime OCI spec capability arrays.
- **Risks**:
  - No deduplication in final `caps`; repeated entries can appear (`basics` + `capAdd` overlap).
  - Behavior of `"ALL"` depends on environment-detected availability, not pure kernel-known set.
  - Validation rejects known-but-unavailable caps early, which is safer but can surprise users in constrained environments.
- **Study notes**:
  - Confirm call sites expect possible duplicates/order preservation.
  - Check tests around `ALL` + drop/add combinations and restricted Docker-in-Docker environments.

---

### `sources/virtualization-containers/moby/daemon/pkg/oci/caps/utils_linux.go`
- **Purpose**: Linux-specific initialization of capability knowledge and availability.
- **Important symbols/config**:
  - `initCapsOnce sync.Once`: one-time lazy init.
  - `initCaps()`:
    - `rawCaps := ccaps.Known()` (kernel-known set via containerd lib).
    - `curCaps, err := ccaps.Current()` (current environment-available set).
    - On `Current()` failure: logs error and sets `allCaps = rawCaps` (compatibility fallback).
    - Builds `knownCaps` with `nil` markers for unavailable caps when `curCaps` is known.
- **Dependencies**:
  - Stdlib: `context`, `slices`, `sync`.
  - containerd: `pkg/cap` and `log`.
- **Integration role**:
  - Supplies authoritative runtime capability availability used by normalization and tweak logic.
- **Risks**:
  - One-time caching (`sync.Once`) means capability changes after startup are not reflected.
  - Fallback on detection failure may over-advertise capabilities (`allCaps = rawCaps`), deferring failure to OCI runtime/kernel.
  - Uses `context.TODO()` for logging context (no request-scoped metadata).
- **Study notes**:
  - Verify whether daemon lifecycle assumptions make one-time caching acceptable.
  - Check operational cases where `ccaps.Current()` fails (rootless, restricted containers) and user-facing effects.

---

### `sources/virtualization-containers/moby/daemon/pkg/oci/caps/utils_other.go`
- **Purpose**: Non-Linux stub via build tag `//go:build !linux`.
- **Important symbols/config**:
  - `initCaps()` no-op; comment indicates no capabilities on Windows.
- **Dependencies**: none.
- **Integration role**:
  - Enables cross-platform compilation by satisfying shared API while effectively disabling capability logic outside Linux.
- **Risks**:
  - Global vars remain zero-value (`nil` slices/maps); callers must tolerate non-Linux semantics.
- **Study notes**:
  - Confirm non-Linux call paths avoid capability mutation/validation assumptions that require initialized maps.

