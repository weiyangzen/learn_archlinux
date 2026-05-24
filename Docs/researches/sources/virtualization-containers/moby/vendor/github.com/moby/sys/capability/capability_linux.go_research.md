# Research: sources/virtualization-containers/moby/vendor/github.com/moby/sys/capability/capability_linux.go

Source group: `group-033842-211c63119d6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/sys/capability/CHANGELOG.md`
- Purpose: Release history for the vendored `github.com/moby/sys/capability` fork, documenting API and behavior changes since fork from `syndtr/gocapability`.
- Important symbols/configuration: Version milestones `v0.1.0` to `v0.4.0`; key API additions include `GetAmbient`/`SetAmbient`/`ResetAmbient`, `GetBound`/`DropBound`, `ListKnown`, `ListSupported`; deprecation of `List`; `Apply` behavior change for nonzero `pid`.
- Dependencies: References pkg.go.dev docs, GitHub release tags, and PR links for traceability.
- Integration role: Primary source to reconcile vendored behavior with upstream assumptions, especially for capability mutation semantics and deprecations.
- Risks: If local code assumes pre-`0.4.0` `Apply` behavior on nonzero pid, upgrades can cause new errors; deprecated APIs may remain in call sites.
- Study notes: Treat `v0.4.0` as the key behavioral boundary (nonzero pid apply rejection + ambient/bounding API split).

## `sources/virtualization-containers/moby/vendor/github.com/moby/sys/capability/LICENSE`
- Purpose: BSD-2-Clause-style license terms for redistribution and disclaimer.
- Important symbols/configuration: Conditions require retaining copyright notice and disclaimer in source/binary distributions.
- Dependencies: Legal metadata only.
- Integration role: Governs compliance for vendoring and redistribution in Moby.
- Risks: Packaging/distribution pipelines must preserve required notices.
- Study notes: Keep this file intact across vendor syncs.

## `sources/virtualization-containers/moby/vendor/github.com/moby/sys/capability/README.md`
- Purpose: Minimal package overview: maintained fork for Linux capability primitives.
- Important symbols/configuration: Points to `CHANGELOG.md`; references `capabilities(7)` and alternative `libcap` Go bindings.
- Dependencies: External docs (`man7`, pkg.go.dev).
- Integration role: Entry-point orientation for maintainers inspecting vendored module intent.
- Risks: Sparse docs; implementation details must be read from source for edge-case behavior.
- Study notes: Use changelog + code together; README alone is not operational guidance.

## `sources/virtualization-containers/moby/vendor/github.com/moby/sys/capability/capability.go`
- Purpose: Public API surface and interface contract for process/file capabilities.
- Important symbols/configuration: `Capabilities` interface (`Get/Set/Unset/Fill/Clear/Load/Apply` etc.); constructors `NewPid/NewPid2`, `NewFile/NewFile2`; top-level helpers `LastCap`, ambient/bounding getters/setters.
- Dependencies: Delegates platform-specific behavior to internal functions (`newPid`, `newFile`, `lastCap`, ambient/bound funcs).
- Integration role: Stable facade used by callers; hides Linux vs non-Linux implementation split.
- Risks: Deprecated constructors (`NewPid`, `NewFile`) auto-call `Load`, which may differ from newer call patterns; callers may miss required explicit `Load` when migrating to `*2`.
- Study notes: API design now favors explicit load lifecycle (`New*2` + optional `Load`) and explicit ambient/bounding ops.

## `sources/virtualization-containers/moby/vendor/github.com/moby/sys/capability/capability_linux.go`
- Purpose: Linux implementation for process and file capability state management.
- Important symbols/configuration:  
  - Kernel cap versions: `linuxCapVer1/2` unsupported, `linuxCapVer3` active fallback target.  
  - Cached probes via `sync.OnceValues`: `lastCap()` from `/proc/sys/kernel/cap_last_cap`, `capVersion()` via `capget`.  
  - Core structs: `capsV3` (process caps + bounds + ambient), `capsFile` (xattr-backed file caps).  
  - `Apply` logic enforces `pid==0`, handles bounds drop with `CAP_SETPCAP`, capset for `CAPS`, ambient reset+re-raise flow.
- Dependencies: `os`, `bufio`, `/proc/*/status` parsing (`CapBnd`, `CapAmb`), raw syscall wrappers (`capget/capset/prctl`, xattr helpers) from `syscall_linux.go`.
- Integration role: Behavioral core used by API layer on Linux builds.
- Risks:  
  - Capability changes are privilege-sensitive and partially kernel-version dependent (`EINVAL` intentionally ignored in some paths).  
  - `Apply` only mutates current process; remote pid mutation is explicitly blocked.  
  - `/proc` parsing and capability masks must stay aligned with kernel formatting/limits.
- Study notes: Distinguish three domains: process caps (`E/P/I`), bounding set, ambient set; apply semantics differ per domain.

## `sources/virtualization-containers/moby/vendor/github.com/moby/sys/capability/capability_noop.go`
- Purpose: Non-Linux stub implementation.
- Important symbols/configuration: Build tag `//go:build !linux`; shared sentinel `errNotSup`; all constructors/helpers return unsupported errors.
- Dependencies: `errors` only.
- Integration role: Keeps API compile-compatible on non-Linux while making runtime behavior explicit.
- Risks: Cross-platform callers must handle `not supported` paths instead of assuming Linux semantics.
- Study notes: `LastCap` returns `-1` with error on non-Linux, matching changelog note about broader availability with failure semantics.

## `sources/virtualization-containers/moby/vendor/github.com/moby/sys/capability/enum.go`
- Purpose: Type system and constants for capability sets (`CapType`) and Linux capability IDs (`Cap`).
- Important symbols/configuration:  
  - `CapType` bitflags: `EFFECTIVE`, `PERMITTED`, `INHERITABLE`, `BOUNDING`, `AMBIENT`; grouped aliases `CAPS`, `BOUNDS`, `AMBS`.  
  - Capability constants up to `CAP_CHECKPOINT_RESTORE (40)`.  
  - `List` deprecated; `ListKnown` and `ListSupported` preferred (`ListSupported` filters by `LastCap`).
- Dependencies: `slices.DeleteFunc` (Go stdlib), generated `list()` from `enum_gen.go`, runtime `LastCap`.
- Integration role: Shared vocabulary and filtering logic used across API and stringification paths.
- Risks: Capability enum can lag new kernel capabilities; `ListSupported` correctness depends on `LastCap` availability.
- Study notes: `ListKnown` is compile-time knowledge; `ListSupported` is runtime kernel-aware subset.

## `sources/virtualization-containers/moby/vendor/github.com/moby/sys/capability/enum_gen.go`
- Purpose: Generated mapping layer for `Cap.String()` and canonical capability list ordering.
- Important symbols/configuration: `Cap.String()` switch and `list()` returning all known constants.
- Dependencies: Generated from `go generate` directive in `enum.go`.
- Integration role: Avoids manual drift in string/display names and list construction.
- Risks: Manual edits are unsafe (`DO NOT EDIT`); regeneration required when adding new `Cap` constants.
- Study notes: Consistent textual names here feed logs/debug output and `mkStringCap` results.

## `sources/virtualization-containers/moby/vendor/github.com/moby/sys/capability/syscall_linux.go`
- Purpose: Low-level Linux syscall and xattr plumbing for capability operations.
- Important symbols/configuration:  
  - Raw syscall wrappers: `capget`, `capset`, `prctl`, `prctlRetInt`.  
  - Ambient `prctl` constants (`pr_CAP_AMBIENT_*`).  
  - VFS capability xattr model: `security.capability`, version masks (`vfsCapVer1/2`), effective flag, struct `vfscapData`.  
  - `getVfsCap`/`setVfsCap` implement xattr read/write and version-size validation.
- Dependencies: `syscall`, `unsafe`; used directly by Linux capability implementation.
- Integration role: Performance/compatibility-critical substrate (uses `RawSyscall*` directly).
- Risks: Unsafe pointer/syscall code is brittle to ABI mistakes; xattr format/version handling errors can corrupt or reject file capability metadata.
- Study notes: File capabilities are encoded via xattrs and may be absent (`ENODATA` treated as empty v2 default).

