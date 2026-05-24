# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/seccomp/seccomp_unsupported.go

Source group: `group-035640-df630526f808`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/seccomp/conversion.go`
- **Purpose:** Converts OCI runtime-spec seccomp types into this package’s internal seccomp model (`Seccomp`, `Syscall`, `Arg`) and maps architecture/action/operator enums.
- **Important symbols/config:**
  - `goArchToSeccompArchMap`, `specArchToLibseccompArchMap`, `specArchToSeccompArchMap`
  - `specActionToSeccompActionMap`, `specOperatorToSeccompOperatorMap`
  - `GoArchToSeccompArch`, `specToSeccomp`, and per-field converter helpers.
- **Dependencies:** `github.com/opencontainers/runtime-spec/specs-go`, plus internal `types.go` enums.
- **Integration role:** Front-end translation layer used before filter compilation (`BuildFilter` path).
- **Risks:** Unknown arch/action/operator hard-fails; unsupported runtime-spec enum additions can break loading until maps are updated. `ActNotify` is mapped in conversion but not handled later in `toAction`.
- **Study notes:** This file is the compatibility choke-point for spec evolution.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/seccomp/default_linux.go`
- **Purpose:** Defines the built-in Linux default seccomp profile (allowlist + targeted denies).
- **Important symbols/config:**
  - `arches()` returns architecture/sub-architecture fallback map.
  - `DefaultProfile()` builds `Seccomp` with `DefaultAction: ActErrno`, `DefaultErrno: ENOSYS`.
  - Large syscall rule set with conditional `Includes`/`Excludes` by caps and arches.
- **Dependencies:** `golang.org/x/sys/unix` constants for errno, socket families, netlink protocol values.
- **Integration role:** Canonical profile used by `GetDefaultProfile()`, and source for generated JSON profile.
- **Risks:** Very large static rule table is easy to drift from kernel/capability changes; ordering and conditional overlaps matter for behavior.
- **Study notes:** Key policy pattern is “default deny with explicit broad allow + cap-gated exceptions.”

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/seccomp/errno_list.go`
- **Purpose:** Maps symbolic errno names (`"EPERM"`, `"EINVAL"`, etc.) to numeric values.
- **Important symbols/config:** `errnoArch map[string]uint`.
- **Dependencies:** `golang.org/x/sys/unix`; build tag `linux && seccomp`.
- **Integration role:** Used by `getErrno` in profile setup to resolve string errno fields.
- **Risks:** Missing errno symbols cause profile load errors; architecture-specific errno differences are abstracted through `unix`.
- **Study notes:** Supports both symbolic and numeric errno input paths.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/seccomp/filter_linux.go`
- **Purpose:** Compiles a `specs.LinuxSeccomp` profile into a live `libseccomp` filter.
- **Important symbols/config:**
  - `BuildFilter`, `matchSyscall`, `toAction`, `toCondition`, `toCompareOp`.
  - Errors: `ErrSpecNil`, `ErrSpecEmpty`.
  - Calls `filter.SetNoNewPrivsBit(false)`.
- **Dependencies:** `runtime-spec`, `libseccomp-golang`, `x/sys/unix`.
- **Integration role:** Final enforcement bridge from config/spec data to kernel seccomp BPF via libseccomp.
- **Risks:**
  - Unknown syscall names are silently ignored (compatibility-friendly but can weaken intended restrictions).
  - `ActNotify` exists in types/conversion but is not handled in `toAction` (invalid action path).
  - Duplicate-arg-index fallback adds separate conditional rules (legacy behavior) which may differ from strict combined-condition intent.
- **Study notes:** This is the enforcement-critical file; action/operator mapping correctness is high impact.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/seccomp/seccomp.json`
- **Purpose:** JSON-serialized default seccomp profile artifact.
- **Important symbols/config:** Mirrors `DefaultProfile` content: `defaultAction`, `defaultErrnoRet`, `archMap`, and syscall rule set.
- **Dependencies:** Consumed as profile input by loading paths (`LoadProfile*`), likely generated from Go source.
- **Integration role:** Portable/static profile representation for tooling and runtime config ingestion.
- **Risks:** Drift risk if source profile and JSON generation are not kept synchronized.
- **Study notes:** Useful for diffing policy changes independent of Go code.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/seccomp/seccomp_linux.go`
- **Purpose:** Loads/parses seccomp profiles and transforms internal `Seccomp` config into OCI `specs.LinuxSeccomp` after arch/cap filtering.
- **Important symbols/config:**
  - Entry points: `GetDefaultProfile`, `LoadProfile`, `LoadProfileFromBytes`, `LoadProfileFromConfig`.
  - Core transformer: `setupSeccomp`.
  - Helpers: `getArchitectures`, `getErrno`, `createSpecsSyscall`, `inSlice`.
  - `nativeToSeccomp` native arch map.
- **Dependencies:** `encoding/json`, `runtime-spec`, `libseccomp-golang`, `errnoArch`.
- **Integration role:** Main config-normalization stage before validation/filter build.
- **Risks:**
  - If native arch not in `nativeToSeccomp`, `ArchMap` selection may no-op.
  - Capability filtering relies on `rs.Process.Capabilities.Bounding`; missing/partial spec changes rule inclusion.
  - Mixed legacy/new fields (`ErrnoRet` vs `Errno`, `Name` vs `Names`, `Architectures` vs `ArchMap`) can trigger validation errors.
- **Study notes:** This file encodes profile semantics (especially cap/arch conditional pruning), not just decoding.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/seccomp/seccomp_unsupported.go`
- **Purpose:** Non-seccomp/non-Linux fallback stubs.
- **Important symbols/config:** `errNotSupported`; all load/get functions return that error; `IsEnabled`/`IsSupported` return `false`.
- **Dependencies:** `runtime-spec`; build tag `!linux || !seccomp`.
- **Integration role:** Keeps API surface stable across unsupported builds.
- **Risks:** Callers must handle `errNotSupported` gracefully to avoid hard failures on unsupported platforms.
- **Study notes:** Behavior is intentionally explicit fail-fast, not silent disable.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/seccomp/supported.go`
- **Purpose:** Runtime capability probe for seccomp filter support.
- **Important symbols/config:** `IsSupported()` with `sync.Once` cache (`supported`, `supOnce`) using `unix.Prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER, ...)`.
- **Dependencies:** `sync`, `golang.org/x/sys/unix`; build tag `linux && seccomp`.
- **Integration role:** Runtime guard for feature availability checks.
- **Risks:** Any non-`EINVAL` is treated as “supported” (intentional kernel-config probe behavior, not permission check).
- **Study notes:** Distinguishes kernel feature presence from current process privilege state.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/seccomp/types.go`
- **Purpose:** Canonical internal schema for seccomp profiles and rule primitives.
- **Important symbols/config:**
  - Structs: `Seccomp`, `Architecture`, `Syscall`, `Arg`, `Filter`.
  - Enums: `Arch`, `Action`, `Operator`.
  - Back-compat fields: `DefaultErrnoRet`, `ErrnoRet`, `Name` alongside newer forms.
- **Dependencies:** None external; foundational type layer for package.
- **Integration role:** Shared contract across profile loading, conversion, validation, and filter compilation.
- **Risks:** Enum additions must be reflected in converter/compiler mappings; otherwise load/build failures or unsupported action paths.
- **Study notes:** JSON tags define external profile format expectations.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/seccomp/validate_linux.go`
- **Purpose:** Validates seccomp profile text by decoding, normalizing, and attempting filter build.
- **Important symbols/config:** `ValidateProfile(content string)` pipeline:
  - `json.Unmarshal` into `Seccomp`
  - `setupSeccomp(profile, nil)`
  - `BuildFilter(spec)`
- **Dependencies:** `encoding/json`, plus internal `setupSeccomp` and `BuildFilter`; build tag `seccomp`.
- **Integration role:** Preflight checker for profile correctness and libseccomp compatibility.
- **Risks:** Validation depends on host/libseccomp environment; portable profile may fail on host with older libseccomp/kernel syscall knowledge.
- **Study notes:** Stronger than schema validation because it exercises actual filter construction.

