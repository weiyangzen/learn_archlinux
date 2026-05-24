# Research: sources/virtualization-containers/podman/vendor/github.com/moby/sys/capability/capability_linux.go

Source group: `group-035361-19d9833eaa74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/capability/CHANGELOG.md`
- **Purpose**: Release history for the vendored `moby/sys/capability` library, including API additions, behavior changes, and fixes relevant to compatibility/security.
- **Important symbols/configuration**: Versions `0.1.0`→`0.4.0`; highlights include `NewPid2/NewFile2`, `LastCap`, `ListKnown/ListSupported`, ambient/bounding APIs (`GetAmbient`, `SetAmbient`, `ResetAmbient`, `GetBound`, `DropBound`), and `Apply` pid safety fix.
- **Dependencies**: References package docs (`pkg.go.dev`) and release/PR links.
- **Integration role**: Primary source to understand behavior differences across vendored upgrades (especially capability mutation semantics).
- **Risks**: If Podman-side code assumes pre-`0.4.0` behavior, `Apply` on nonzero pid now errors instead of partial/silent effects.
- **Study notes**: Prioritize reading entries for `0.3.0` and `0.4.0`; they contain most API and semantics shifts.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/capability/LICENSE`
- **Purpose**: BSD-style license terms for redistribution/use.
- **Important symbols/configuration**: Standard 2-clause-like conditions and warranty disclaimer.
- **Dependencies**: None (legal text).
- **Integration role**: Governs vendoring and distribution obligations.
- **Risks**: Missing attribution/notice propagation in binary/source redistribution.
- **Study notes**: Ensure downstream packaging preserves copyright + disclaimer.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/capability/README.md`
- **Purpose**: High-level package identity: maintained fork of `syndtr/gocapability` for Linux capabilities primitives.
- **Important symbols/configuration**: Points to `CHANGELOG.md`; links `capabilities(7)` and libcap Go alternative.
- **Dependencies**: External kernel capability model docs.
- **Integration role**: Entry-point orientation for maintainers deciding between this package and alternatives.
- **Risks**: Minimal technical detail; relying on README alone can hide subtle semantics in code/changelog.
- **Study notes**: Treat as pointer doc; real behavior is in `capability*.go` and changelog.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/capability/capability.go`
- **Purpose**: Public API surface and constructors for process/file capability operations.
- **Important symbols/configuration**:
  - `Capabilities` interface: `Get/Set/Unset/Fill/Clear/Load/Apply`, plus formatting helpers.
  - Constructors: deprecated `NewPid/NewFile` (auto-`Load`) and preferred `NewPid2/NewFile2` (no auto-load).
  - Global helpers: `LastCap`, ambient (`GetAmbient/SetAmbient/ResetAmbient`), bounding (`GetBound/DropBound`).
- **Dependencies**: Delegates to platform implementations (`newPid/newFile/lastCap/...`) via build-tag split.
- **Integration role**: Stable contract consumed by higher layers (Podman/runtime code) independent of Linux/non-Linux backend.
- **Risks**: Callers migrating from old constructors may miss explicit `Load`; capability state may be stale/empty if not loaded intentionally.
- **Study notes**: Audit call sites for deprecated constructor usage and assumptions about implicit load.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/capability/capability_linux.go`
- **Purpose**: Linux implementation for process and file capabilities, including parsing `/proc`, prctl-based ambient/bounding ops, and apply semantics.
- **Important symbols/configuration**:
  - Kernel version handling: `linuxCapVer3` active; v1/v2 rejected.
  - Cached probes: `lastCap` from `/proc/sys/kernel/cap_last_cap`; `capVersion` via `capget`.
  - Core structs: `capsV3` (process), `capsFile` (xattr-backed file caps).
  - Key behavior: `Apply` rejects nonzero pid mutation; handles `CAPS`, `BOUNDS`, `AMBS` separately; ignores `EINVAL` for unsupported ambient/bounding operations.
  - `/proc/<pid>/status` parsing of `CapBnd` and `CapAmb`.
- **Dependencies**: `syscall` wrappers (`capget/capset/prctl/getxattr/setxattr`) from `syscall_linux.go`; Linux `/proc` and kernel capability support.
- **Integration role**: Actual enforcement path behind public API on Linux hosts/containers.
- **Risks**:
  - Permission-sensitive operations fail depending on effective caps (notably `CAP_SETPCAP` for bounding changes).
  - Silent compatibility behavior for future cap versions (fallback to v3 assumptions).
  - Ambient operations intentionally degrade on older kernels via ignored `EINVAL`; caller may think changes applied when unsupported.
- **Study notes**: `Apply` ordering matters: bounding drop, caps set, ambient reset+raise. Validate expectations in privilege-transition code.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/capability/capability_noop.go`
- **Purpose**: Non-Linux stub backend.
- **Important symbols/configuration**: Build tag `!linux`; returns `errNotSup` for constructors/helpers.
- **Dependencies**: None beyond stdlib `errors`.
- **Integration role**: Keeps API compilable cross-platform while making behavior explicitly unsupported.
- **Risks**: Cross-platform callers must handle runtime `not supported` errors instead of assuming no-op success.
- **Study notes**: Useful for portability checks and tests that run on non-Linux CI.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/capability/enum.go`
- **Purpose**: Capability type model (`CapType`, `Cap`) and canonical capability constants.
- **Important symbols/configuration**:
  - Bitmask sets: `EFFECTIVE`, `PERMITTED`, `INHERITABLE`, `BOUNDING`, `AMBIENT`; grouped aliases `CAPS`, `BOUNDS`, `AMBS`.
  - Full capability enum up to `CAP_CHECKPOINT_RESTORE (40)`.
  - Discovery APIs: deprecated `List`, current `ListKnown`, kernel-filtered `ListSupported`.
- **Dependencies**: `slices.DeleteFunc` (Go stdlib) and `LastCap`.
- **Integration role**: Shared constants and filtering logic for callers building cap sets programmatically.
- **Risks**: `ListKnown` may include caps unsupported by running kernel; must prefer `ListSupported` for runtime operations.
- **Study notes**: Capability comments mirror kernel semantics; useful reference for least-privilege decisions.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/capability/enum_gen.go`
- **Purpose**: Generated mapping from `Cap` values to string names plus canonical `list()` ordering.
- **Important symbols/configuration**: `Cap.String()` switch and static capability slice in numeric order.
- **Dependencies**: Generated from `go generate` directive in `enum.go`.
- **Integration role**: Human-readable rendering (`StringCap`, logs/debugging) and enumeration source for `ListKnown`.
- **Risks**: Manual edits are unsafe (overwritten); enum drift if generator not rerun after capability additions.
- **Study notes**: If extending caps, update source enum + regenerate to keep strings/list synchronized.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/capability/syscall_linux.go`
- **Purpose**: Low-level Linux syscall/xattr bridge for capability operations.
- **Important symbols/configuration**:
  - Raw syscalls: `SYS_CAPGET`, `SYS_CAPSET`, `SYS_PRCTL`, `SYS_GETXATTR`, `SYS_SETXATTR`.
  - `pr_CAP_AMBIENT*` constants (not in `syscall` package).
  - VFS xattr protocol: `security.capability`, version masks (`v1/v2`), effective flag, payload sizes.
  - Data structs: `capHeader`, `capData`, `vfscapData`.
- **Dependencies**: `syscall`, `unsafe`; assumes Linux kernel ABI stability.
- **Integration role**: Backend plumbing used by `capability_linux.go` for process and file capability persistence.
- **Risks**:
  - Raw syscall usage is architecture/ABI sensitive; incorrect struct layout would be catastrophic.
  - `init()` caches xattr name pointer once; generally fine, but this file is tightly coupled to Go runtime/syscall behavior.
  - Unknown xattr versions return `EINVAL`, potentially breaking on future format changes.
- **Study notes**: Critical file for debugging kernel-interaction failures (`EPERM`, `EINVAL`, `ENODATA`) and file-capability encoding issues.

