# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/sysx/xattr_unsupported.go

Source group: `group-028755-b6f0f7348f5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/sysx/README.md`
- **Purpose**: Declares `sysx` as an internal compatibility shim, intended for temporary patches before upstreaming to `golang.org/x/sys`.
- **Important symbols/config**: No code symbols; policy-level constraint only.
- **Dependencies**: Conceptual dependency on upstream `golang.org/x/sys` evolution.
- **Integration role**: Signals to maintainers that local syscall/xattr behavior here is transitional, not a long-term API surface.
- **Risks**: “Temporary” code can become permanent drift if upstream sync is not maintained.
- **Study notes**: Treat this package as vendored portability glue; verify upstream equivalents before modifying.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/sysx/nodata_linux.go`
- **Purpose**: Defines OS-specific `ENODATA` mapping for Linux.
- **Important symbols/config**: `const ENODATA = syscall.ENODATA`.
- **Dependencies**: Go `syscall` package.
- **Integration role**: Normalizes “no xattr data” style error handling behind one package constant.
- **Risks**: Relies on syscall error equivalence expectations in callers.
- **Study notes**: Compare with other OS mappings to understand cross-platform error semantics.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/sysx/nodata_solaris.go`
- **Purpose**: Defines Solaris fallback for `ENODATA`.
- **Important symbols/config**: `const ENODATA = syscall.ENOENT`; comment says true behavior should be a set (`ENOENT`, `EPERM`).
- **Dependencies**: Go `syscall`.
- **Integration role**: Provides compile-time Solaris behavior despite missing direct `ENODATA` equivalent.
- **Risks**: Known semantic mismatch (single constant vs multi-error set) may cause false negatives/positives in error checks.
- **Study notes**: If Solaris behavior matters, inspect call sites expecting exact `ENODATA` and consider broadened matching.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/sysx/nodata_unix.go`
- **Purpose**: Default Unix (excluding linux/solaris/windows) `ENODATA` mapping.
- **Important symbols/config**: Build tag `!(linux || solaris || windows)`; `const ENODATA = syscall.ENOATTR`.
- **Dependencies**: Go `syscall`.
- **Integration role**: Supplies BSD-like platforms with an attribute-missing equivalent.
- **Risks**: Platform grouping via build tags may hide per-OS edge differences.
- **Study notes**: Confirm target OS uses `ENOATTR` semantics for missing xattrs.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/sysx/xattr.go`
- **Purpose**: Implements xattr helpers for `linux || darwin`, including symlink-following and non-following variants.
- **Important symbols/config**:
  - Build tag: `linux || darwin`
  - Public wrappers: `Listxattr`, `Removexattr`, `Setxattr`, `Getxattr`, `LListxattr`, `LRemovexattr`, `LSetxattr`, `LGetxattr`
  - Internals: `defaultXattrBufferSize = 128`, `listxattrAll`, `getxattrAll`
  - Retry logic on `unix.ERANGE` with zero-length probe to fetch required size.
- **Dependencies**: `golang.org/x/sys/unix`, `bytes`.
- **Integration role**: Centralizes robust buffer-sizing behavior for xattr syscalls so callers avoid manual `ERANGE` loops.
- **Risks**:
  - TOCTOU-style size changes between probe and second read can still race.
  - String conversion assumes null-delimited names; malformed kernel/userland responses would propagate.
- **Study notes**: `listxattrAll/getxattrAll` are the core portability/value-add; wrappers are thin syscall adapters.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/sysx/xattr_unsupported.go`
- **Purpose**: Non-`linux/darwin` fallback stubs for xattr API.
- **Important symbols/config**:
  - Build tag: `!linux && !darwin`
  - `errUnsupported` includes runtime OS in message.
  - Write/remove ops return `errUnsupported`; list ops return empty slices.
- **Dependencies**: `errors`, `runtime`.
- **Integration role**: Preserves API availability across platforms without build failures.
- **Risks**:
  - Inconsistent semantics: reads/lists often return empty success instead of unsupported error.
  - `LGetxattr` returns `[]byte{}, nil` (not `errUnsupported`), which can mask unsupported behavior as “attribute empty/present”.
- **Study notes**: Callers must not interpret empty-success as definitive absence unless platform support is known; this file encodes permissive compatibility over strict failure.

