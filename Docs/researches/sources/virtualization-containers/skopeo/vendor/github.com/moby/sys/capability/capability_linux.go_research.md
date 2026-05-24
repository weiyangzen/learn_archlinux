# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/capability/capability_linux.go

Source group: `group-037362-4e1dc245af2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/capability/CHANGELOG.md`
- **Purpose**: Release history for the vendored `moby/sys/capability` fork, documenting API and behavior changes since the fork point from `syndtr/gocapability`.
- **Important symbols/config**: Version milestones `0.1.0`→`0.4.0`; notable API additions (`GetAmbient`, `SetAmbient`, `ResetAmbient`, `GetBound`, `DropBound`, `ListKnown`, `ListSupported`); deprecations (`List`, older constructors usage pattern).
- **Dependencies**: References Keep a Changelog/SemVer conventions, pkg.go.dev API docs, upstream GitHub release and PR links.
- **Integration role**: Primary compatibility signal for vendored consumers (like Skopeo) to understand behavior shifts, especially around `Apply`, ambient/bounding handling, and deprecated APIs.
- **Risks**: Upstream behavior changes may silently alter runtime privilege semantics if vendor version is bumped without review (e.g., `Apply` now errors for nonzero `pid`).
- **Study notes**: Treat `0.4.0` as key for privilege-flow changes; cross-check code paths for ambient/bounding operations and deprecated constructor migration (`NewPid2`/`NewFile2` + optional `Load`).

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/capability/LICENSE`
- **Purpose**: BSD-2-Clause-style license text governing redistribution/use.
- **Important symbols/config**: Two redistribution conditions (retain copyright/conditions/disclaimer in source and binary forms).
- **Dependencies**: None in code; legal dependency for downstream distribution compliance.
- **Integration role**: Enables legal vendoring in Skopeo distribution artifacts.
- **Risks**: Compliance risk if license text is omitted from binary/docs packaging.
- **Study notes**: Keep this file intact during vendoring updates; ensure attribution pipeline includes it.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/capability/README.md`
- **Purpose**: High-level package description and provenance (fork from unmaintained `syndtr/gocapability`).
- **Important symbols/config**: Links to `capabilities(7)`, changelog, Go reference, and alternative `libcap` Go binding.
- **Dependencies**: External docs/man pages and pkg.go.dev.
- **Integration role**: Orientation doc for maintainers deciding API usage or alternatives.
- **Risks**: Minimal technical risk; could become stale versus actual vendored code behavior.
- **Study notes**: Use with changelog for migration context; README itself is intentionally lightweight.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/capability/capability.go`
- **Purpose**: Public API surface: `Capabilities` interface, constructors, and top-level helpers for kernel/file/ambient/bounding capability operations.
- **Important symbols/config**:
  - `Capabilities` methods: `Get/Set/Unset/Fill/Clear/Load/Apply` etc.
  - Constructors: `NewPid`, `NewPid2`, `NewFile`, `NewFile2` (`NewPid`/`NewFile` are deprecated eager-load variants).
  - Global helpers: `LastCap`, `GetAmbient/SetAmbient/ResetAmbient`, `GetBound/DropBound`.
- **Dependencies**: Delegates to platform-specific implementations (`newPid`, `newFile`, `lastCap`, etc.) resolved by build tags.
- **Integration role**: Stable abstraction boundary used by callers; hides Linux/raw-syscall details and noop behavior on non-Linux.
- **Risks**: Misuse risk around deprecated constructors or forgetting `Load` after `*2` constructors; capability mutation is security-sensitive.
- **Study notes**: Prefer `NewPid2`/`NewFile2` + explicit `Load` when state read is needed; separate ambient/bounding APIs can avoid broad `Apply` calls.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/capability/capability_linux.go`
- **Purpose**: Linux implementation of process/file capability state management and mutation.
- **Important symbols/config**:
  - Kernel version constants: `linuxCapVer1/2/3`; only v3 used for operations.
  - Cached probes: `lastCap` from `/proc/sys/kernel/cap_last_cap`, `capVersion` via `capget`.
  - Core structs/types: `capsV3` (process caps), `capsFile` (xattr-backed file caps).
  - Apply behavior: blocks nonzero-`pid` mutation; handles `CAPS`, `BOUNDS`, `AMBS` separately; ignores `EINVAL` for unsupported ambient/bounding operations.
  - Parses `/proc/<pid>/status` (`CapBnd`, `CapAmb`) in `Load`.
- **Dependencies**: `syscall` wrappers (`capget/capset/prctl/getxattr/setxattr`) from `syscall_linux.go`, `/proc` filesystem, kernel capability semantics.
- **Integration role**: Execution engine behind all Linux privilege reads/writes in this vendored package.
- **Risks**:
  - Privilege-sensitive failure modes (`CAP_SETPCAP` required for some bound/ambient changes).
  - Partial-kernel support handling (ambient pre-4.3 paths ignore `EINVAL`).
  - Races/staleness if process caps change externally between `Load` and `Apply`.
  - `Apply` now intentionally refuses cross-process mutation (`pid != 0`).
- **Study notes**: Focus review on `Apply` ordering (bounds, caps, ambient reset+raise) and `/proc` parsing assumptions; this is the highest-impact file for runtime behavior.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/capability/capability_noop.go`
- **Purpose**: Non-Linux stub implementation (`//go:build !linux`).
- **Important symbols/config**: Shared `errNotSup = errors.New("not supported")`; all constructors/helpers return unsupported results.
- **Dependencies**: Go build tags only.
- **Integration role**: Preserves cross-platform compilation while making capability operations explicit runtime no-ops/errors outside Linux.
- **Risks**: Caller may not handle `not supported` errors on non-Linux paths.
- **Study notes**: Important for portability tests; ensure higher layers degrade gracefully when this backend is active.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/capability/enum.go`
- **Purpose**: Capability type system and canonical capability constants, plus list APIs.
- **Important symbols/config**:
  - `CapType` bitflags (`EFFECTIVE`, `PERMITTED`, `INHERITABLE`, `BOUNDING`, `AMBIENT`, grouped `CAPS/BOUNDS/AMBS`).
  - `Cap` enum constants `CAP_CHOWN` through `CAP_CHECKPOINT_RESTORE`.
  - `List` (deprecated), `ListKnown`, `ListSupported` (`LastCap`-filtered).
  - `//go:generate go run enumgen/gen.go` drives generated string/list code.
- **Dependencies**: `slices.DeleteFunc` (Go stdlib), runtime `LastCap`.
- **Integration role**: Shared vocabulary for API calls and user-facing formatting.
- **Risks**: Enum drift risk if Linux adds capabilities and vendored copy is stale; `ListKnown` may exceed kernel support, so callers should prefer `ListSupported` when acting on host state.
- **Study notes**: Keep generated file in sync with this source on updates; review kernel header alignment during vendor bumps.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/capability/enum_gen.go`
- **Purpose**: Generated mapping of `Cap` enum to lowercase string names and `list()` ordering.
- **Important symbols/config**: `Cap.String()` switch and `list()` slice of all known constants.
- **Dependencies**: Generated from `enum.go` via `go generate`.
- **Integration role**: Supports stable display/serialization and enumeration used by `ListKnown`/`ListSupported`.
- **Risks**: Manual edits would be lost/regress; generation mismatch could break naming consistency.
- **Study notes**: Treat as derived artifact; verify regeneration when capability constants change.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/capability/syscall_linux.go`
- **Purpose**: Low-level Linux syscall/xattr glue for capability operations.
- **Important symbols/config**:
  - Raw syscall wrappers: `capget`, `capset`, `prctl`, `prctlRetInt`.
  - PRCTL constants for ambient operations (`pr_CAP_AMBIENT_*`).
  - VFS xattr constants/format: `security.capability`, version masks (`vfsCapVer1/v2`), effective flag.
  - `vfscapData` structure and `getVfsCap`/`setVfsCap` encoding/decoding logic.
- **Dependencies**: `syscall`, `unsafe`, kernel syscall ABI, xattr behavior.
- **Integration role**: Foundation used by higher-level Linux logic (`capability_linux.go`) for all kernel interactions.
- **Risks**:
  - Raw syscall ABI sensitivity (arch/kernel differences, structure layout correctness).
  - `unsafe` pointer usage and xattr size/version validation are correctness-critical.
  - Initialization of `_vfsXattrName` in `init()` must succeed for xattr operations.
- **Study notes**: This is the main syscall boundary; audit error translation paths (`ENODATA`, `EINVAL`) and vfs cap version handling for compatibility.

