# Research: sources/virtualization-containers/runc/libcontainer/seccomp/seccomp_unsupported.go

Source group: `group-037045-f0b82c61c94d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/libcontainer/seccomp/config.go`

- **Purpose**: String-to-internal-type translation and capability reporting for seccomp profile fields (operators, actions, arch, flags), plus feature introspection helpers used by `runc features`.
- **Important symbols/configuration**:
  - `operators`, `actions`, `archs`: canonical mapping tables from libseccomp/runtime-spec-style strings to runc internal values.
  - `flags`: known seccomp flags for this runc version, including special `flagTsync` (recognized by runc but not runtime-spec).
  - `KnownOperators/Actions/Archs/Flags`: advertised known vocabulary.
  - `SupportedFlags`: runtime-supported subset gated by `Enabled` and `FlagSupported(...)`.
  - `ConvertStringToOperator/Action/Arch`: strict validators returning typed values or errors.
- **Dependencies**:
  - Internal: `github.com/opencontainers/runc/libcontainer/configs`.
  - Runtime spec: `github.com/opencontainers/runtime-spec/specs-go`.
  - Go stdlib utilities: `maps`, `slices`, `fmt`.
- **Integration role**:
  - Sits at API boundary between JSON/spec-like strings and libcontainer seccomp types.
  - Feeds CLI capability reporting (`runc features`) and pre-validation before filter construction.
- **Risks**:
  - Drift risk when new libseccomp/spec constants appear but maps/flags aren’t updated.
  - `KnownFlags()` returns backing slice directly; callers should treat as read-only.
- **Study notes**:
  - Compare this file’s known sets with `setFlag` switch in `seccomp_linux.go` (must stay in sync).
  - `flagTsync` behavior is intentionally compatibility-oriented, not strict spec-driven.

---

### `sources/virtualization-containers/runc/libcontainer/seccomp/doc.go`

- **Purpose**: Package-level documentation marker; declares package intent (“runc-specific helpers for loading/managing seccomp profiles”).
- **Important symbols/configuration**: None beyond package comment.
- **Dependencies**: None.
- **Integration role**: Documentation entry point for `seccomp` package consumers.
- **Risks**: Low; only risk is docs becoming stale relative to implementation.
- **Study notes**: Useful anchor when navigating generated package docs.

---

### `sources/virtualization-containers/runc/libcontainer/seccomp/seccomp_linux.go`

- **Purpose**: Linux+cgo+seccomp implementation of filter creation, rule translation, flag application, kernel load path, and support probing.
- **Important symbols/configuration**:
  - Build tag: `//go:build cgo && seccomp`.
  - `InitSeccomp(config *configs.Seccomp)`: core pipeline:
    1. validate config/default action,
    2. enforce notify constraints (`API >= 6`, forbid `write` notify/default notify),
    3. create filter, add arch/flags,
    4. optional optimize (`SetOptimize(2)` for large rulesets),
    5. `SetNoNewPrivsBit(false)`,
    6. translate/add syscall rules (`matchCall`),
    7. `patchbpf.PatchAndLoad(...)`, return notify FD or `-1`.
  - `setFlag` + `unknownFlagError`: flag behavior and compatibility checks.
  - `FlagSupported`: distinguishes unknown vs version/kernel unsupported via typed errors.
  - Translators: `getAction`, `getOperator`, `getCondition`.
  - `matchCall`: rule emission with special handling for multiple conditions on same argument index.
  - `Enabled = true`, `Version()`.
- **Dependencies**:
  - External: `github.com/seccomp/libseccomp-golang`, `golang.org/x/sys/unix`, `github.com/sirupsen/logrus`.
  - Internal: `configs`, `patchbpf`, runtime-spec flag types.
- **Integration role**:
  - Runtime enforcement layer for container syscall policy.
  - Connects high-level config to low-level libseccomp program load.
  - Cooperates with parent/agent notify handoff flow (explicit `write` prohibition rationale).
- **Risks**:
  - Subtle behavior around `SCMP_ACT_NOTIFY` can deadlock init if misused (guarded here).
  - Unknown syscall names are ignored with debug log (possible silent policy weakening if user expects strict failure).
  - Rule semantics for repeated arg indices intentionally preserve legacy behavior; may surprise users expecting conjunctive conditions.
  - Flag support depends on both kernel and libseccomp versions.
- **Study notes**:
  - Track the comment-linked sync contract: when adding flags, update `config.go`, integration tests, and `patchbpf`.
  - Investigate `patchbpf.PatchAndLoad` for final BPF mutations and notify FD plumbing.
  - Review libseccomp API-level requirements around notify and optimization behavior across versions.

---

### `sources/virtualization-containers/runc/libcontainer/seccomp/seccomp_unsupported.go`

- **Purpose**: Non-linux / no-cgo / no-seccomp fallback implementation.
- **Important symbols/configuration**:
  - Build tag: `//go:build !linux || !cgo || !seccomp`.
  - `ErrSeccompNotEnabled`.
  - `InitSeccomp`: errors only when non-nil seccomp config is provided.
  - `FlagSupported`: always unsupported.
  - `Version`: `0,0,0`.
  - `Enabled = false`.
- **Dependencies**:
  - Internal configs + runtime-spec type imports to keep API shape identical.
- **Integration role**:
  - Compile-time polymorphic stub matching Linux implementation’s API.
  - Allows upper layers to call seccomp helpers unconditionally and branch by `Enabled`/errors.
- **Risks**:
  - If callers ignore `ErrSeccompNotEnabled`, they may assume policy enforcement exists when it doesn’t.
- **Study notes**:
  - Compare caller behavior in higher layers to confirm fail-closed vs fail-open expectations when seccomp is unavailable.

