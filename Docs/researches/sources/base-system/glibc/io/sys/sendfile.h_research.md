# Research: sources/base-system/glibc/io/sys/sendfile.h

Source group: `group-002354-b03ce7032cf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/io/sys/fcntl.h`
- **Purpose**: Thin compatibility wrapper so code including `<sys/fcntl.h>` gets `<fcntl.h>`.
- **Important symbols/config**: No local declarations; all API comes from `<fcntl.h>`.
- **Dependencies**: Directly depends on libc’s `<fcntl.h>`.
- **Integration role**: Preserves historical include paths across Unix codebases.
- **Risks**: Behavior entirely follows `<fcntl.h>`; portability issues are inherited, not introduced here.
- **Study notes**: Treat this as an alias header; real analysis belongs in `fcntl.h`/`bits/fcntl*.h`.

### `sources/base-system/glibc/io/sys/poll.h`
- **Purpose**: Declares `poll`/`ppoll` interface and `struct pollfd` for readiness-based I/O multiplexing.
- **Important symbols/config**:
  - `typedef unsigned long nfds_t`
  - `struct pollfd { int fd; short events; short revents; }`
  - `poll(...)`
  - GNU-only `ppoll(...)` behind `__USE_GNU`
  - Time64 redirect path via `__USE_TIME64_REDIRECTS` and `__ppoll64`
  - Fortify hook via `<bits/poll2.h>` when `__USE_FORTIFY_LEVEL > 0`
- **Dependencies**: `<features.h>`, `<bits/poll.h>`, optionally signal/time type headers.
- **Integration role**: Public ABI surface mapped to arch-specific event bits and optional fortified checks.
- **Risks**:
  - Feature-test macros change visible API (`ppoll` absent unless GNU extensions enabled).
  - Time64 redirect macros can silently alter symbol targets.
  - `poll` is a cancellation point; thread-cancel semantics matter in callers.
- **Study notes**: Cross-read `bits/poll.h` for event constants and `bits/poll2.h` for fortify diagnostics.

### `sources/base-system/glibc/io/sys/sendfile.h`
- **Purpose**: Declares zero/low-copy file-descriptor-to-descriptor transfer API.
- **Important symbols/config**:
  - `sendfile(int out_fd, int in_fd, off_t *offset, size_t count)`
  - `sendfile64(...)` under `__USE_LARGEFILE64`
  - Redirection of `sendfile` to `sendfile64` under `__USE_FILE_OFFSET64`
- **Dependencies**: `<features.h>`, `<sys/types.h>`.
- **Integration role**: Provides large-file aware ABI selection via preprocessor redirects.
- **Risks**:
  - `off_t` width differs by feature macros; mismatched compilation flags can cause ABI confusion.
  - Offset pointer semantics are subtle (`NULL` uses file position, non-`NULL` uses/updates pointed offset).
- **Study notes**: Verify call sites for large-file consistency and partial-write handling.

### `sources/base-system/glibc/io/sys/stat.h`
- **Purpose**: Core file metadata/permissions/timestamps header (`stat` family + mode/type macros + creation/chmod APIs).
- **Important symbols/config**:
  - Type exports gated by standards macros (`__USE_XOPEN`, `__USE_UNIX98`, etc.): `dev_t`, `ino_t`, `off_t`, `blkcnt_t`, etc.
  - File type/mode macros: `S_IF*`, `S_IS*`, `S_IRUSR`...`S_IRWXO`, `ACCESSPERMS`, `ALLPERMS`.
  - Syscalls/wrappers: `stat`, `fstat`, `fstatat`, `lstat`, `chmod`, `fchmod`, `mkdir`, `mknod`, `mkfifo`, `umask`, `utimensat`, `futimens`, etc.
  - Large-file/time transitions via `__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`, `__USE_TIME64_REDIRECTS` and redirects to `*64` / `*_time64`.
  - GNU extension include: `<bits/statx.h>` under `__USE_GNU`.
- **Dependencies**: `<features.h>`, `<bits/types.h>`, `<bits/stat.h>`, optional `<bits/types/struct_timespec.h>`, `<bits/statx.h>`.
- **Integration role**: Major libc compatibility hub bridging POSIX/XOPEN/GNU feature sets and ABI redirection strategy.
- **Risks**:
  - Heavy macro gating means API surface varies significantly by compile flags.
  - 32-bit/64-bit `off_t` and time64 redirects can create binary/interface mismatches across translation units.
  - Some semantics differ by platform/kernel support (`lchmod`, type predicates, `statx` availability).
- **Study notes**: Track which `__USE_*` flags your build enables; inspect generated preprocessed output for actual visible prototypes.

### `sources/base-system/glibc/io/sys/statfs.h`
- **Purpose**: Filesystem statistics API (`statfs`, `fstatfs`) with LFS variants.
- **Important symbols/config**:
  - `statfs`, `fstatfs`
  - `statfs64`, `fstatfs64` under `__USE_LARGEFILE64`
  - Redirects when `__USE_FILE_OFFSET64`
- **Dependencies**: `<features.h>`, `<bits/statfs.h>` for struct definitions.
- **Integration role**: Exposes non-POSIX but common Linux/Unix filesystem-info interface.
- **Risks**:
  - `struct statfs` is system-specific; field interpretation is not portable.
  - LFS macro configuration affects type widths and symbol mapping.
- **Study notes**: Compare with `statvfs` for more standardized semantics.

### `sources/base-system/glibc/io/sys/statvfs.h`
- **Purpose**: POSIX-style filesystem statistics API (`statvfs`, `fstatvfs`) and related count types.
- **Important symbols/config**:
  - Type aliases `fsblkcnt_t`, `fsfilcnt_t` mapped to 32/64-bit variants by `__USE_FILE_OFFSET64`
  - `statvfs`, `fstatvfs`
  - `statvfs64`, `fstatvfs64` under `__USE_LARGEFILE64`
  - Redirects under `__USE_FILE_OFFSET64`
- **Dependencies**: `<features.h>`, `<bits/statvfs.h>`.
- **Integration role**: Standardized filesystem-capacity/inode query layer with LFS-aware ABI switching.
- **Risks**:
  - Same symbol/type width pitfalls as other LFS headers.
  - Consumers may assume `statvfs` and `statfs` fields are interchangeable when they are not.
- **Study notes**: Prefer this header for POSIX-portable code; verify `f_frsize`/`f_bsize` usage correctness in callers.

### `sources/base-system/glibc/io/sys/vfs.h`
- **Purpose**: Compatibility include path for systems expecting `statfs` APIs in `<sys/vfs.h>`.
- **Important symbols/config**: No declarations; includes `<sys/statfs.h>`.
- **Dependencies**: `<sys/statfs.h>`.
- **Integration role**: Legacy alias preserving source compatibility.
- **Risks**: No independent logic; inherits all `statfs` portability caveats.
- **Study notes**: Equivalent entry point to `sys/statfs.h`; avoid duplicate assumptions in portability layers.

