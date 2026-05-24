# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/seccomp/seccomp_unsupported.go

Source group: `group-027928-4651acb92f18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/seccomp/conversion.go`
- **Purpose:** Converts between OCI runtime-spec seccomp types, Go arch strings, internal seccomp model types, and libseccomp arch strings.
- **Important symbols/config:** `goArchToSeccompArchMap`, `specArchToLibseccompArchMap`, `specArchToSeccompArchMap`, `specActionToSeccompActionMap`, `specOperatorToSeccompOperatorMap`; functions `GoArchToSeccompArch`, `specToSeccomp`, and per-field converters.
- **Dependencies:** `github.com/opencontainers/runtime-spec/specs-go`; internal `Arch/Action/Operator/Seccomp/Syscall/Arg` types.
- **Integration role:** Core translation layer used before filter construction (`BuildFilter`) so profile parsing and runtime filter loading share one internal representation.
- **Risks:** Missing map entries break profile loading with explicit errors; `specActionToSeccompActionMap` supports `ActNotify` but later `toAction` path does not, creating a potential conversion/build mismatch; GOARCH coverage is incomplete vs defined `Arch` constants (e.g., `riscv64` absent here).
- **Study notes:** `specToSeccomp` expands each `LinuxSyscall.Names` entry into separate internal syscall records, which affects rule granularity and debugging.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/seccomp/default_linux.go`
- **Purpose:** Defines the built-in default seccomp allow/deny profile and architecture map.
- **Important symbols/config:** `arches()` architecture/sub-architecture mapping; `DefaultProfile()` with `DefaultAction=ActErrno`, `DefaultErrno=ENOSYS`, large syscall ruleset, conditional capability/arch includes/excludes, and errno-specific denials (`EPERM`, `EINVAL`).
- **Dependencies:** `golang.org/x/sys/unix` for errno values and socket constants (`AF_VSOCK`, `AF_NETLINK`, `NETLINK_AUDIT`); internal seccomp types.
- **Integration role:** Source of the canonical profile returned by `GetDefaultProfile`; also serialized into `seccomp.json` (generated artifact parity target).
- **Risks:** Very large static list is drift-prone with kernel syscall evolution; rule ordering/overlap can create unintuitive effective policy (e.g., syscall present in broad allowlist plus later capability-specific rules); architecture-specific syscall names can go stale.
- **Study notes:** Policy design is mostly allowlist with targeted conditional deny/allow exceptions to preserve least privilege while supporting common container workloads.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/seccomp/errno_list.go`
- **Purpose:** Maps errno string names to numeric values for Linux+seccomp builds.
- **Important symbols/config:** `errnoArch` map used by profile parsing (`"EPERM" -> unix.EPERM`, etc.).
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Enables user/profile JSON to specify errnos symbolically (`"EPERM"`) instead of numeric codes.
- **Risks:** Manual table maintenance; unknown symbol causes profile setup failure; Linux-specific semantics only.
- **Study notes:** `getErrno` also accepts decimal numeric strings, so this map is fallback for symbolic names.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/seccomp/filter_linux.go`
- **Purpose:** Builds a `libseccomp` filter from OCI seccomp spec and adds syscall rules/conditions.
- **Important symbols/config:** `BuildFilter`, `matchSyscall`, `toAction`, `toCondition`, `toCompareOp`; exported errors `ErrSpecNil`, `ErrSpecEmpty`.
- **Dependencies:** `github.com/opencontainers/runtime-spec/specs-go`, `github.com/seccomp/libseccomp-golang`, `golang.org/x/sys/unix`, internal conversion helpers.
- **Integration role:** Final compilation stage from profile spec into enforceable kernel filter object.
- **Risks:** Unknown syscall names are silently ignored (compatibility-friendly but can hide policy mistakes); `toAction` lacks `ActNotify` handling despite earlier mapping support; argument index is used directly in a fixed-size array (malformed `Index > 5` could panic).
- **Study notes:** Duplicate-argument-index conditions intentionally fall back to legacy “one condition per rule” behavior for compatibility.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/seccomp/seccomp.json`
- **Purpose:** JSON form of the default seccomp profile, suitable for loading/validation as external config.
- **Important symbols/config:** `defaultAction` `SCMP_ACT_ERRNO`, `defaultErrnoRet` `38` (`ENOSYS`), `archMap`, and full syscall rule list with conditional `includes`/`excludes` and per-rule errno overrides.
- **Dependencies:** Schema matches `Seccomp`/`Syscall`/`Filter` structs in `types.go`.
- **Integration role:** Portable artifact for consumers that want the same default policy without compiling Go profile constructors.
- **Risks:** Must stay synchronized with `default_linux.go`; stale JSON yields behavior divergence between compiled default and loaded default.
- **Study notes:** Content mirrors code-defined default almost 1:1 and appears intended as generated output.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/seccomp/seccomp_linux.go`
- **Purpose:** Loads seccomp profiles from JSON/bytes/struct, resolves architecture and errno fields, filters rules by runtime arch/capabilities, and outputs OCI `LinuxSeccomp`.
- **Important symbols/config:** `GetDefaultProfile`, `LoadProfile`, `LoadProfileFromBytes`, `LoadProfileFromConfig`, `setupSeccomp`, `getErrno`, `getArchitectures`, `nativeToSeccomp`, `createSpecsSyscall`.
- **Dependencies:** `encoding/json`, `strconv`, `github.com/opencontainers/runtime-spec/specs-go`, `github.com/seccomp/libseccomp-golang`, `errnoArch`.
- **Integration role:** Main entrypoint from user/profile config into normalized OCI seccomp spec used later by `BuildFilter`.
- **Risks:** `nativeToSeccomp` covers limited arches, so `archMap` expansion may be skipped on unsupported native arch strings; capability filtering checks bounding set only; includes/excludes behavior depends on `rs` being non-nil (validation path may not reflect runtime capability filtering).
- **Study notes:** If profile has neither default action nor syscalls, seccomp is treated as disabled (`nil` config result), not an error.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/seccomp/seccomp_unsupported.go`
- **Purpose:** Non-linux or non-seccomp build fallback stubs.
- **Important symbols/config:** `errNotSupported`; all load/default functions return that error; `IsEnabled`/`IsSupported` return `false`.
- **Dependencies:** `github.com/opencontainers/runtime-spec/specs-go`.
- **Integration role:** Keeps API surface stable across build targets while clearly signaling feature unavailability.
- **Risks:** Callers must handle these errors explicitly or they may assume policy loaded when it did not.
- **Study notes:** Build tags cleanly separate behavior from linux+seccomp implementation files.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/seccomp/supported.go`
- **Purpose:** Runtime seccomp support detection on linux+seccomp builds.
- **Important symbols/config:** `IsSupported` with `sync.Once` cache; `unix.Prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER, ...) != EINVAL` heuristic.
- **Dependencies:** `sync`, `golang.org/x/sys/unix`.
- **Integration role:** Feature gate for enabling seccomp paths in runtime logic.
- **Risks:** Relies on errno semantics from `prctl`; unusual kernel/LSM behavior could theoretically produce false positives/negatives.
- **Study notes:** Caching avoids repeated `prctl` probing and keeps check cheap after first call.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/seccomp/types.go`
- **Purpose:** Defines seccomp configuration schema and constants used across profile load/validate/build paths.
- **Important symbols/config:** `Seccomp`, `Architecture`, `Arch`, `Action`, `Operator`, `Arg`, `Filter`, `Syscall`; includes backward-compat fields (`DefaultErrnoRet`, `ErrnoRet`) and newer string forms (`DefaultErrno`, `Errno`).
- **Dependencies:** None external in this file.
- **Integration role:** Contract between JSON profiles, internal processing, OCI conversion, and libseccomp rule building.
- **Risks:** Backward-compat dual fields can create precedence ambiguity if both are set; extending enums requires updating conversion/build switch maps in multiple files.
- **Study notes:** `Syscall` supports both `name` and `names`, but loaders enforce mutual exclusivity.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/seccomp/validate_linux.go`
- **Purpose:** Validates a seccomp profile string by parsing it, converting it to OCI spec, and compiling a libseccomp filter.
- **Important symbols/config:** `ValidateProfile(content string)`.
- **Dependencies:** `encoding/json`, internal `setupSeccomp`, `BuildFilter`.
- **Integration role:** Pre-flight checker for profile correctness before runtime use.
- **Risks:** Validation with `setupSeccomp(..., nil)` may not fully emulate capability-dependent rule filtering from a real spec context; still catches syntax/type/conversion/build issues.
- **Study notes:** This is a strong validation path because it reaches actual filter construction, not just schema decoding.

