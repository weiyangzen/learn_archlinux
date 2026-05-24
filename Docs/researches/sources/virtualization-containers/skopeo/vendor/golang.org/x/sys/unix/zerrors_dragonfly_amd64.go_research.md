# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_dragonfly_amd64.go

Source group: `group-037631-1a67d0291732`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_darwin_amd64.go`

**Purpose**
- Auto-generated Darwin/amd64 syscall constant surface for `golang.org/x/sys/unix`.
- Provides numeric ABI bindings for socket/ioctl/fs/tty/memory flags, errno values, signal numbers, and lookup tables (`errorList`, `signalList`).

**Important symbols/config**
- Build constraint: `//go:build amd64 && darwin`.
- Generation markers: `mkerrors.sh -m64` + `cgo -godefs -- -m64 _const.go` (not hand-maintained).
- Large constant blocks include `AF_*`, `SO_*`, `IPPROTO_*`, `IPV6_*`, `MAP_*`, `O_*`, `SIOC*`, `TIOC*`.
- Error/signal bindings: typed aliases like `EACCES = syscall.Errno(...)`, `SIGTERM = syscall.Signal(...)`.
- String mapping tables: `errorList` and `signalList` support name/description resolution.

**Dependencies**
- Direct import: `syscall`.
- Indirectly tied to Darwin kernel/userland header values at generation time.

**Integration role**
- Used by higher-level `unix` package APIs so vendored Skopeo code can compile and behave correctly on macOS Intel.
- Centralizes platform-specific numeric values instead of scattering literals in call sites.

**Risks**
- Manual edits are unsafe and will be overwritten by regeneration.
- Vendored snapshot can drift from newer macOS SDK/kernel constants.
- Wrong build target selection (non-`darwin/amd64`) will silently pick a different file and possibly different semantics.

**Study notes**
- Treat as ABI data, not business logic.
- When debugging odd syscall behavior, verify this file’s constants against current `x/sys` upstream and target SDK.


## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_darwin_arm64.go`

**Purpose**
- Same function as the amd64 variant, but for Darwin/arm64 (Apple Silicon).
- Exposes generated constant/error/signal bindings and name tables for `unix` on this target.

**Important symbols/config**
- Build constraint: `//go:build arm64 && darwin`.
- Same generation pipeline (`mkerrors.sh`, `cgo -godefs`).
- Contains the same structural sections: platform constants, typed errno/signal constants, `errorList`, `signalList`.
- In this provided snapshot, Darwin amd64 and arm64 tables are effectively the same shape/content.

**Dependencies**
- `syscall` import only.
- Numeric definitions are derived from Darwin headers used during generation.

**Integration role**
- Ensures vendored code compiles/runs with correct syscall numerics on macOS ARM hardware.
- Enables architecture-specific file selection without changing higher-level code.

**Risks**
- Architecture-specific files can diverge over time; assuming parity with amd64 may become wrong.
- Regeneration against different SDK versions can alter constants and behavior across releases.
- As with all generated vendor files, stale copies can mask upstream bugfixes.

**Study notes**
- Keep this file and the amd64 Darwin peer in sync via upstream updates, not manual patching.
- Good checkpoint: compare this file against current `golang.org/x/sys/unix` when updating toolchains.


## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_dragonfly_amd64.go`

**Purpose**
- Auto-generated DragonFly BSD/amd64 syscall constant map for `golang.org/x/sys/unix`.
- Supplies DragonFly-specific numeric ABI values, errno/signal constants, and text tables.

**Important symbols/config**
- Build constraint: `//go:build amd64 && dragonfly`.
- Generation path identical in pattern, but values and available symbols differ materially from Darwin.
- Notable DragonFly-specific surface includes:
- Additional/variant signals: `SIGTHR`, `SIGCKPT`, `SIGCKPTEXIT`.
- DragonFly-specific errno entries like `EDOOFUS`, `EASYNC`, `ENOMEDIUM`.
- Different constant values/semantics for common names (`O_CLOEXEC`, `MS_SYNC`, route/socket/ioctl flag sets).
- Expanded interface/media/protocol constants and BPF/ioctl differences.

**Dependencies**
- `syscall` import.
- Derived from DragonFly BSD headers at generation time.

**Integration role**
- Provides correct low-level bindings so shared Go unix code can target DragonFly without conditional literals in business code.
- Critical for networking, routing, interface management, and device/ioctl operations on this OS.

**Risks**
- Cross-OS assumptions are dangerous: same symbol name can map to different numbers/behavior than Darwin/Linux.
- Error interpretation can differ due to DragonFly-only errno set and descriptions.
- Stale generated vendor data can break edge syscall paths even if compilation succeeds.

**Study notes**
- For portability work, diff this file against Darwin/Linux peers before reusing constants.
- Prefer symbolic constants everywhere; never hardcode numeric values across OS targets.

