# Research: sources/virtualization-containers/runc/libcontainer/configs/validate/validator_test.go

Source group: `group-037035-a63a6b5fb2f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/libcontainer/configs/validate/doc.go`
- **Purpose:** Package doc stub; declares `validate` as helpers for config validation.
- **Important symbols/configuration:** Only `package validate` comment.
- **Dependencies:** None.
- **Integration role:** Enables Go package documentation and package-level intent.
- **Risks:** None functionally; no runtime logic.
- **Study notes:** Treat as package metadata, not behavior.

## `sources/virtualization-containers/runc/libcontainer/configs/validate/intelrdt.go`
- **Purpose:** Provides indirection points for Intel RDT capability checks.
- **Important symbols/configuration:** Package vars `intelRdtIsEnabled`, `intelRdtIsCATEnabled`, `intelRdtIsMBAEnabled` default to `intelrdt` package funcs.
- **Dependencies:** `github.com/opencontainers/runc/libcontainer/intelrdt`.
- **Integration role:** Used by validator logic and overridden in tests to simulate kernel/platform capability states.
- **Risks:** Global mutable function vars are test-friendly but can cause interference if tests run with unsafe shared mutation patterns.
- **Study notes:** This is a deliberate seam for deterministic unit tests of `intelrdtCheck`.

## `sources/virtualization-containers/runc/libcontainer/configs/validate/intelrdt_test.go`
- **Purpose:** Table-driven tests for Intel RDT validation paths.
- **Important symbols/configuration:** `TestValidateIntelRdt`; per-case toggles for mocked capability funcs and `configs.IntelRdt` values (`ClosID`, `L3CacheSchema`, `MemBwSchema`).
- **Dependencies:** `testing`, `configs`, `intelrdt`, `Validate`.
- **Integration role:** Verifies behavior of `intelrdtCheck` inside full `Validate` pipeline.
- **Risks:** Relies on global function var mutation; mitigated by `t.Cleanup` reset.
- **Study notes:** Encodes key policy: config forbidden when RDT unsupported; CAT/MBA schema gated by feature availability; `ClosID` sanitization rules.

## `sources/virtualization-containers/runc/libcontainer/configs/validate/rootless.go`
- **Purpose:** Enforces rootless-EUID constraints for namespace mappings and mount `uid=`/`gid=` options.
- **Important symbols/configuration:** `rootlessEUIDCheck`, `rootlessEUIDMappings`, `rootlessEUIDMount`; checks `RootlessEUID`, `NEWUSER`, private userns, `UIDMappings`/`GIDMappings`, and mount option resolution through `HostUID`/`HostGID`.
- **Dependencies:** `configs.Config`, stdlib `errors/fmt/strconv/strings`.
- **Integration role:** Called by `Validate` to fail early on rootless-incompatible config.
- **Risks:** Mount option parsing is string-based and intentionally ignores non-integer values for unknown options; safe but may miss malformed-but-non-numeric forms.
- **Study notes:** Uses `strings.SplitSeq` for allocation-friendly iteration; policy is about mapping validity, not device allowlisting.

## `sources/virtualization-containers/runc/libcontainer/configs/validate/rootless_test.go`
- **Purpose:** Verifies rootless validation success/failure and benchmarks mount-option scan path.
- **Important symbols/configuration:** `rootlessEUIDConfig()` fixture; tests for missing userns/mappings and `uid=`/`gid=` mapping range behavior; `BenchmarkRootlessEUIDMount`.
- **Dependencies:** `testing`, `configs`, `Validate`, `rootlessEUIDMount`.
- **Integration role:** Guards rootless policy regressions and provides a performance signal for mount option parsing.
- **Risks:** Assumes `/var` rootfs exists in test env.
- **Study notes:** Good map of expected mapping semantics (`uid=0` valid, out-of-range invalid, range-expanded mappings valid).

## `sources/virtualization-containers/runc/libcontainer/configs/validate/validator.go`
- **Purpose:** Central validation pipeline for `configs.Config`, with strict errors and relaxed warning checks.
- **Important symbols/configuration:**  
  - `Validate` ordered checks: `cgroupsCheck`, `rootfs`, `network`, `netdevices`, `uts`, `security`, `namespaces`, `sysctl`, `intelrdtCheck`, `rootlessEUIDCheck`, `mountsStrict`, `scheduler`, `ioPriority`, `memoryPolicy`; warns via `mountsWarn`.
  - `rootfs`: absolute/non-symlink canonicalization.
  - `devValidName`/`netdevices`: interface name constraints and rootless restrictions.
  - `namespaces`: NEWUSER/NEWCGROUP/NEWTIME kernel support and config consistency.
  - `convertSysctlVariableToDotsSeparator` + `sysctl`: namespace-scoped sysctl allowlist/denylists, host-netns detection (`isHostNetNS`).
  - `intelrdtCheck`: RDT/CAT/MBA capability gating and `ClosID` checks.
  - `cgroupsCheck`: cgroup v1/v2 compatibility and memory swap conversion validation.
  - `mountsStrict`: bind mount data-option ban and idmapped mount constraints.
  - `scheduler`, `ioPriority`, `memoryPolicy`: field-range/policy coherence checks.
- **Dependencies:** `configs`, `cgroups`, OCI `specs-go`, SELinux library, `logrus`, `golang.org/x/sys/unix`, stdlib path/os/sync/strings/errors/fmt.
- **Integration role:** Main guardrail before container setup; enforces policy aligned with kernel/runtime constraints and backward compatibility warnings.
- **Risks:**  
  - Validation order matters; first failure masks later issues.  
  - Some checks depend on host kernel/filesystem state (`/proc/...`, namespace paths), so outcomes vary by environment.  
  - Warning-only mount destination behavior preserves compatibility but may allow legacy ambiguous configs.
- **Study notes:** This file is the policy core; read alongside `specconv` comments referenced in userns logic to understand where some invariants are enforced.

## `sources/virtualization-containers/runc/libcontainer/configs/validate/validator_test.go`
- **Purpose:** Broad regression suite for validator behavior across namespaces, sysctls, mounts, idmap, scheduler, I/O priority, netdevice naming, and user sysctls.
- **Important symbols/configuration:**  
  - `TestValidate*` family covers success/failure matrices.  
  - Environment-gated tests (`t.Skip`) for userns/timens/root.  
  - `TestValidateIDMapMounts` targets `mountsStrict` directly with many edge cases.  
  - `TestDevValidName` validates kernel-like interface naming constraints.
- **Dependencies:** `testing`, stdlib `os/path/filepath/strings/errors`, `configs`, `specs-go`, `unix`.
- **Integration role:** Executable spec for expected policy; strongest source for intended edge-case behavior.
- **Risks:** Some tests are host-dependent (`/proc` features, root-required bind-mount test), so CI matrix must include compatible kernels/privileges.
- **Study notes:** Use this file as the quickest way to infer intended contract for each validator function, especially ambiguous mount/sysctl/userns interactions.

