# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/sys/capability/capability_linux.go

Source group: `group-027773-979e4cf2b54b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/capability/CHANGELOG.md`
- **Purpose**: Release history for vendored `github.com/moby/sys/capability`; documents API and behavior changes affecting downstream callers.
- **Important symbols/config**:
  - v0.4.0 adds explicit ambient/bounding helpers: `GetAmbient`, `SetAmbient`, `ResetAmbient`, `GetBound`, `DropBound`.
  - `Apply` behavior tightened: now errors for non-zero pid (prevents accidental self-modification when targeting other pid).
  - `List` deprecated in favor of `ListKnown`/`ListSupported`.
- **Dependencies**: References pkg.go.dev API docs and GitHub release/PR links; no runtime dependency.
- **Integration role**: Primary compatibility map for maintainers updating vendored code or diagnosing behavior shifts across Buildah updates.
- **Risks**:
  - Updaters may miss breaking/deprecation notes (`CAP_LAST_CAP` removal, Go >=1.21, `List` deprecation).
  - Security-sensitive semantics changed (`Apply` pid handling); stale assumptions can cause privilege bugs.
- **Study notes**:
  - Key versions for consumers: `0.1.0` (fork+breaking), `0.3.0` (list API split), `0.4.0` (ambient/bound API + safer `Apply`).

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/capability/LICENSE`
- **Purpose**: BSD-style license terms for redistribution/use.
- **Important symbols/config**: Copyright ownership includes original `gocapability` author and current maintainers.
- **Dependencies**: Legal metadata only.
- **Integration role**: Governs vendoring/compliance obligations in Buildah distribution artifacts.
- **Risks**:
  - Must preserve copyright + disclaimer in source/binary redistribution.
- **Study notes**:
  - Standard permissive license; no copyleft propagation constraints.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/capability/README.md`
- **Purpose**: High-level package identity and scope (Linux capabilities primitives), fork provenance, alt library reference.
- **Important symbols/config**:
  - Points to `CHANGELOG.md` for behavior details.
  - Mentions alternative: `kernel.org/.../libcap/cap`.
- **Dependencies**: External docs (`capabilities(7)`, pkg.go.dev badge).
- **Integration role**: Orientation doc for maintainers deciding whether to use/replace this package.
- **Risks**:
  - Minimal API detail; readers must inspect code/changelog for correctness-sensitive usage.
- **Study notes**:
  - Confirms this is a maintained fork replacing seemingly unmaintained upstream.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/capability/capability.go`
- **Purpose**: Public API contract (`Capabilities` interface) and top-level constructors/helpers for process/file capability operations.
- **Important symbols/config**:
  - `Capabilities` methods: `Get/Set/Unset`, `Empty/Full`, `Fill/Clear`, `Load`, `Apply`.
  - Constructors:
    - Deprecated eager-load: `NewPid`, `NewFile`.
    - Preferred lazy-init: `NewPid2`, `NewFile2` (+ optional `Load`).
  - Global helpers: `LastCap`, ambient APIs, bounding APIs.
- **Dependencies**: Delegates implementation to platform-specific internal funcs (`newPid`, `newFile`, `lastCap`, etc.).
- **Integration role**: Stable API entrypoint used by vendored consumers; abstraction allows Linux vs non-Linux behavior split.
- **Risks**:
  - Callers using deprecated constructors may pay unnecessary syscall/procfs cost.
  - Privilege-sensitive operations (`Apply`, ambient/bound changes) can fail due to missing kernel support or privileges.
- **Study notes**:
  - API separates in-memory mutation (`Set/Clear`) from kernel/file write (`Apply`), important for transactional usage patterns.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/capability/capability_linux.go`
- **Purpose**: Linux implementation of process/file capability manipulation, including procfs parsing and `prctl`/cap syscalls orchestration.
- **Important symbols/config**:
  - Kernel capability version handling: rejects v1/v2, uses v3 fallback for unknown future versions.
  - `lastCap` cached via `sync.OnceValues`, reads `/proc/sys/kernel/cap_last_cap`.
  - Core impl types:
    - `capsV3` for process capabilities (`capget/capset`, bounds/ambient arrays).
    - `capsFile` for file xattr-backed capabilities.
  - `Apply` safeguards:
    - Refuses non-zero pid modifications.
    - Bounding drops only if `CAP_SETPCAP` effective.
    - Ignores `EINVAL` for unsupported caps/older kernels (ambient before 4.3).
  - `/proc/<pid>/status` parsing for `CapBnd`/`CapAmb`.
- **Dependencies**:
  - Stdlib: `os`, `bufio`, `fmt`, `syscall`, `sync`, `strings`, `strconv`.
  - Internal syscall wrappers (`capget`, `capset`, `prctl`, xattr helpers in `syscall_linux.go`).
- **Integration role**: Runtime engine for capability state inspection/mutation on Linux containers/hosts.
- **Risks**:
  - Highly privilege- and kernel-version-dependent behavior; silent compatibility paths (ignoring `EINVAL`) may hide unsupported features.
  - Bounds/ambient loaded from procfs text parse; format assumptions are kernel-coupled.
  - `Fill` sets broad bitmasks (except inheritable), risky if applied without pruning.
- **Study notes**:
  - Security-critical logic centers on `Apply`; review this first when auditing privilege transitions.
  - Process and file capability models are distinct (`capsV3` vs `capsFile`) with different supported CapType domains.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/capability/capability_noop.go`
- **Purpose**: Non-Linux stub implementation behind `//go:build !linux`.
- **Important symbols/config**:
  - Shared `errNotSup = errors.New("not supported")`.
  - All constructors/helpers return unsupported errors/default false values.
- **Dependencies**: `errors` only.
- **Integration role**: Keeps cross-platform builds compiling while making capability operations explicitly unavailable.
- **Risks**:
  - Cross-platform consumers must handle runtime `not supported` errors; otherwise feature paths may fail unexpectedly.
- **Study notes**:
  - `LastCap()` returns `-1` + error on non-Linux; callers should not rely on value if error is non-nil.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/capability/enum.go`
- **Purpose**: Defines capability set types (`CapType`) and Linux capability enum (`Cap`) plus list APIs.
- **Important symbols/config**:
  - Bitmask sets: `EFFECTIVE`, `PERMITTED`, `INHERITABLE`, `BOUNDING`, `AMBIENT`; grouped as `CAPS`, `BOUNDS`, `AMBS`.
  - Capability constants `CAP_CHOWN`..`CAP_CHECKPOINT_RESTORE` (0..40).
  - API surface:
    - Deprecated `List()`.
    - `ListKnown()` (compile-time known list).
    - `ListSupported()` filters by runtime `LastCap()`.
  - Uses `slices.DeleteFunc` (Go stdlib modern API).
- **Dependencies**: Generated helper `list()` from `enum_gen.go`; runtime `LastCap()`.
- **Integration role**: Shared type system for all get/set/filter operations and string conversions.
- **Risks**:
  - `ListKnown` can exceed kernel support; use `ListSupported` when applying to live system.
  - Future kernel capabilities require library update to appear in known list.
- **Study notes**:
  - This file is both semantics (bitmask contract) and capability vocabulary for callers.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/capability/enum_gen.go`
- **Purpose**: Generated mapping layer from `Cap` values to string names and ordered capability list.
- **Important symbols/config**:
  - `func (c Cap) String() string` switch mapping.
  - `func list() []Cap` authoritative order for `ListKnown`.
  - Marked generated: “DO NOT EDIT”.
- **Dependencies**: Driven by `go generate` hook in `enum.go`.
- **Integration role**: Supplies readable names for diagnostics and canonical iteration order.
- **Risks**:
  - Manual edits will be lost/regenerated; enum drift if generator or source constants change without regeneration.
- **Study notes**:
  - Useful checkpoint when validating whether a capability is recognized by this vendored version.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/capability/syscall_linux.go`
- **Purpose**: Low-level Linux syscall/xattr bindings for capability operations.
- **Important symbols/config**:
  - Raw syscall wrappers: `capget`, `capset`, `prctl`, `prctlRetInt`.
  - Ambient prctl constants (`pr_CAP_AMBIENT_*`) defined locally.
  - VFS xattr constants:
    - name `security.capability`
    - version masks (`vfsCapVer1`, `vfsCapVer2`)
    - effective flag (`vfsCapFlageffective`).
  - `vfscapData` struct encodes on-disk xattr format + internal `version`.
  - `getVfsCap` interprets xattr payload; `setVfsCap` writes it.
- **Dependencies**: `syscall`, `unsafe`.
- **Integration role**: Foundation layer used by `capability_linux.go`; directly controls kernel interface correctness/perf.
- **Risks**:
  - Raw syscalls + `unsafe` require strict struct layout correctness; subtle bugs can corrupt capability operations.
  - xattr format/version handling is kernel ABI-sensitive.
  - Typo-like constant name `vfsCapFlageffective` is benign but easy to misread during maintenance.
- **Study notes**:
  - Behavior for files without xattr: `ENODATA` treated as empty v2 state.
  - Effective bit semantics in xattr are derived/packed via magic flag logic, not independent persisted arrays.

