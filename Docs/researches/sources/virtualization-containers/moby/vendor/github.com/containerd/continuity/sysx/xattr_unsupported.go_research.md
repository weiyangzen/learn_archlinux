# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/sysx/xattr_unsupported.go

Source group: `group-033211-3db1de186f0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/sysx/README.md`
- **Purpose**: Declares `sysx` as an internal compatibility layer with temporary patches intended to be upstreamed to `golang.org/x/sys`.
- **Important symbols/config**: No code symbols; policy-level note only.
- **Dependencies**: Conceptual dependency on upstream `golang/sys`.
- **Integration role**: Signals that this vendored package is a stopgap shim, not a stable public API.
- **Risks**: Temporary forks can drift from upstream behavior and security fixes.
- **Study notes**: Treat this package as portability glue; check upstream `x/sys` status when debugging.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/sysx/nodata_linux.go`
- **Purpose**: Linux-specific mapping for “no xattr data” error.
- **Important symbols/config**: `const ENODATA = syscall.ENODATA`.
- **Dependencies**: Go `syscall` package.
- **Integration role**: Normalizes platform-specific errno handling for callers that test missing xattr data.
- **Risks**: Relies on `syscall` constants being stable across Go/platform combinations.
- **Study notes**: This is selected only on Linux via file naming/build constraints.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/sysx/nodata_solaris.go`
- **Purpose**: Solaris fallback mapping for “no data” behavior.
- **Important symbols/config**: `const ENODATA = syscall.ENOENT`; comment notes true behavior should include a set (`ENOENT`, `EPERM`).
- **Dependencies**: Go `syscall`.
- **Integration role**: Lets shared code compile and perform approximate missing-data checks on Solaris.
- **Risks**: Known semantic mismatch (single errno used where multiple may occur) can cause false negatives/positives in error classification.
- **Study notes**: The inline comment is an explicit technical debt marker.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/sysx/nodata_unix.go`
- **Purpose**: Default Unix (excluding linux/solaris/windows) mapping for missing xattr data.
- **Important symbols/config**: Build tag `!(linux || solaris || windows)`; `ENODATA = syscall.ENOATTR`.
- **Dependencies**: Go `syscall`.
- **Integration role**: Provides BSD/macOS-style errno aliasing where `ENOATTR` is canonical.
- **Risks**: Broad catch-all build tag may include platforms with slightly different errno semantics.
- **Study notes**: This file is the non-Linux Unix fallback in the ENODATA abstraction set.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/sysx/xattr.go`
- **Purpose**: Implements xattr operations for Linux/Darwin with robust dynamic buffer sizing.
- **Important symbols/config**: Build tag `linux || darwin`; exported wrappers `Listxattr`, `Getxattr`, `Setxattr`, `Removexattr`, and `L*` variants; `defaultXattrBufferSize = 128`; helpers `listxattrAll`, `getxattrAll`.
- **Dependencies**: `golang.org/x/sys/unix` for syscalls; `bytes` for splitting null-delimited name lists.
- **Integration role**: Core portability API used by higher-level continuity logic to read/write xattrs consistently across supported OSes.
- **Risks**:  
  - Retry loop handles `ERANGE` only; other transient errors are returned directly.  
  - Time-of-check/time-of-use races are possible between size probe and second read if xattrs mutate concurrently.
- **Study notes**: Uses standard syscall pattern: try small buffer, on `ERANGE` query exact size with empty buffer, retry with right-sized allocation.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/sysx/xattr_unsupported.go`
- **Purpose**: Stub implementations for non-Linux/non-Darwin platforms.
- **Important symbols/config**: Build tag `!linux && !darwin`; `errUnsupported` includes `runtime.GOOS`.
- **Dependencies**: `errors`, `runtime`.
- **Integration role**: Keeps API surface compile-compatible on unsupported OSes without real xattr support.
- **Risks**: Behavior is inconsistent across methods:  
  - `Listxattr`/`LListxattr` return empty list with `nil` error (silent unsupported).  
  - `Getxattr` returns `errUnsupported`, but `LGetxattr` returns empty bytes with `nil` error (likely surprising).  
  This can mask portability issues in callers.
- **Study notes**: Callers must not infer “xattrs absent” from empty results alone; they should treat platform support explicitly.

