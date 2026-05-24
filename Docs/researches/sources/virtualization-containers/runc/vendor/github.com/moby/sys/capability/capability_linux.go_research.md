# Research: sources/virtualization-containers/runc/vendor/github.com/moby/sys/capability/capability_linux.go

Source group: `group-037106-568d1666bf45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/capability/CHANGELOG.md`
- **Purpose**: Release history for vendored `moby/sys/capability`; documents API evolution and behavior changes relevant to compatibility/security.
- **Important symbols/config**: Versions `0.1.0`→`0.4.0`; notable APIs: `NewPid2/NewFile2`, `LastCap`, `ListKnown/ListSupported`, ambient/bounding helpers, `Apply`.
- **Dependencies**: References pkg.go.dev API docs, GitHub release/PR links, SemVer + Keep a Changelog conventions.
- **Integration role**: Critical for understanding behavior shifts in vendored code (especially privilege-changing operations), and for backport/audit decisions in `runc`.
- **Risks**:  
  - `Apply` behavior changed in `0.4.0` to error on nonzero pid; older assumptions could silently affect current process.  
  - Deprecated API (`List`, `NewPid`, `NewFile`) may linger in downstream code.
- **Study notes**: Prioritize `0.3.0` and `0.4.0` entries for current runtime semantics and security-sensitive changes.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/capability/LICENSE`
- **Purpose**: BSD-style 2-clause license text for redistribution/use.
- **Important symbols/config**: Copyright owners (`Capability Authors`, original `syndtr`).
- **Dependencies**: None (legal artifact).
- **Integration role**: Governs compliance for vendoring/distribution in `runc`.
- **Risks**: Missing license propagation in binary/source redistributions would be a compliance issue.
- **Study notes**: Treat as standard permissive license with warranty disclaimer.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/capability/README.md`
- **Purpose**: High-level package description; notes fork origin and alternatives.
- **Important symbols/config**: Links to `capabilities(7)`, changelog, and alternative `libcap` Go package.
- **Dependencies**: External docs (`man7`, `pkg.go.dev`).
- **Integration role**: Quick orientation for capability model and maintenance status (fork from unmaintained upstream).
- **Risks**: Minimal technical detail; cannot rely on README alone for semantics.
- **Study notes**: Use as entry point; defer to code/changelog for actual behavior.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/capability/capability.go`
- **Purpose**: Public API surface and interface contract for process/file capabilities.
- **Important symbols/config**:  
  - `Capabilities` interface (`Get/Set/Unset/Fill/Clear/Load/Apply`, etc.).  
  - Constructors: deprecated `NewPid/NewFile` (auto-`Load`) vs preferred `NewPid2/NewFile2` (no auto-load).  
  - Global helpers: `LastCap`, ambient (`GetAmbient/SetAmbient/ResetAmbient`), bounding (`GetBound/DropBound`).
- **Dependencies**: Delegates to platform-specific internals (`newPid/newFile/lastCap/...`).
- **Integration role**: Stable facade used by consumers; deprecations signal migration path to explicit loading and clearer side effects.
- **Risks**:  
  - Confusion from deprecated constructors can cause unnecessary syscalls or mistaken state assumptions.  
  - Capability mutations are inherently privilege-sensitive.
- **Study notes**: Treat `Load` as state refresh boundary; prefer `*2` constructors for explicit lifecycle control.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/capability/capability_linux.go`
- **Purpose**: Linux implementation for process and file capability manipulation.
- **Important symbols/config**:  
  - Kernel version handling: `linuxCapVer3`, `newPid` fallback for future versions.  
  - `capsV3` struct stores effective/permitted/inheritable + bounding + ambient bitsets.  
  - `Load` reads `capget` plus `/proc/<pid>/status` (`CapBnd`, `CapAmb`).  
  - `Apply` enforces `pid==0`, applies `BOUNDS`, `CAPS`, `AMBS`; ignores `EINVAL` for unsupported caps/kernels.  
  - File path mode via `capsFile` and VFS xattrs (`getVfsCap/setVfsCap`).
- **Dependencies**: `os`, `/proc`, raw capability syscalls wrappers, PRCTL helpers, xattr functions, `sync.OnceValues`.
- **Integration role**: Core runtime logic used by container/runtime code to inspect and set process/file privileges.
- **Risks**:  
  - Privilege requirements (`CAP_SETPCAP`) and kernel feature gaps can make operations partially effective.  
  - `ignoreEINVAL` may mask unsupported-cap failures by design; callers must interpret resulting state carefully.  
  - Bitmask logic depends on `LastCap`; stale assumptions about cap ranges can mislead audits.
- **Study notes**: `Apply` sequencing matters: bounds drop, then `capset`, then ambient reset/raise; this ordering affects final privilege state.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/capability/capability_noop.go`
- **Purpose**: Non-Linux stub implementation.
- **Important symbols/config**: Build tag `!linux`; all operations return `errNotSup`.
- **Dependencies**: `errors` only.
- **Integration role**: Keeps package buildable cross-platform while clearly denying unsupported runtime behavior.
- **Risks**: Cross-platform callers must handle errors; assuming capability support outside Linux will fail.
- **Study notes**: Useful for portability tests; functional capability behavior exists only on Linux path.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/capability/enum.go`
- **Purpose**: Type definitions and canonical capability constants.
- **Important symbols/config**:  
  - `CapType` flags (`EFFECTIVE`, `PERMITTED`, `INHERITABLE`, `BOUNDING`, `AMBIENT`; grouped as `CAPS/BOUNDS/AMBS`).  
  - `Cap` constants `CAP_CHOWN`..`CAP_CHECKPOINT_RESTORE` with extensive semantics comments.  
  - Listing helpers: deprecated `List`, modern `ListKnown`, kernel-aware `ListSupported`.
- **Dependencies**: `slices.DeleteFunc` (Go stdlib) and `LastCap`.
- **Integration role**: Shared vocabulary for API calls, rendering, and kernel support filtering.
- **Risks**:  
  - `ListKnown` may include caps absent on running kernel; use `ListSupported` for runtime-safe sets.  
  - Constant drift vs kernel headers would affect correctness until package updates.
- **Study notes**: Comments encode intended security meaning; good reference for least-privilege reviews.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/capability/enum_gen.go`
- **Purpose**: Generated mapping utilities for capability names and known capability list.
- **Important symbols/config**: `Cap.String()` switch and `list()` ordered slice.
- **Dependencies**: Generated from `go generate` pipeline referenced in `enum.go`.
- **Integration role**: Supports stable string output and enumeration used by `ListKnown/ListSupported`.
- **Risks**: Manual edits are unsafe; generator drift or stale generated file can desync names/constants.
- **Study notes**: Any capability constant changes should regenerate this file to keep output/list integrity.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/capability/syscall_linux.go`
- **Purpose**: Low-level Linux syscall/xattr bridge layer.
- **Important symbols/config**:  
  - Raw syscall wrappers: `capget`, `capset`, `prctl`, `prctlRetInt`.  
  - PRCTL ambient constants (`pr_CAP_AMBIENT_*`).  
  - VFS capability xattr schema constants (`security.capability`, version masks/sizes).  
  - `vfscapData` struct and `getVfsCap/setVfsCap` serialization logic.
- **Dependencies**: `syscall`, `unsafe`; kernel ABI details.
- **Integration role**: Foundation under higher-level API; correctness here determines all effective capability operations.
- **Risks**:  
  - ABI-sensitive code (`unsafe.Pointer`, struct layout, raw syscall numbers).  
  - xattr parsing/version handling errors can corrupt file capability interpretation.  
  - `init()` global pointer setup for xattr name is critical for later syscalls.
- **Study notes**: This file is the right place to inspect when debugging kernel-version or architecture-specific capability failures.

