# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/internal/fs/zsyscall_windows.go

Source group: `group-032892-b6fb76822030`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/internal/fs/doc.go`
- **Purpose:** Package doc stub declaring `internal/fs` as Win32 filesystem support.
- **Important symbols/config:** Only `package fs`; no runtime logic.
- **Dependencies:** None.
- **Integration role:** Serves as package-level documentation anchor for the internal Windows FS abstraction used by `go-winio`.
- **Risks:** No functional risk here; risk is purely documentation drift if implementation evolves.
- **Study notes:** Use this as entry marker only; real behavior is in `fs.go` and generated syscall glue.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/internal/fs/fs.go`
- **Purpose:** Windows-only (`//go:build windows`) FS constants/types and thin wrappers aligned to Win32/NT file APIs.
- **Important symbols/config:**
  - `CreateFile` syscall declaration (via `mkwinsyscall` codegen).
  - Access/right bitmasks: `AccessMask`, `GENERIC_*`, `FILE_*`, `STANDARD_RIGHTS_*`.
  - Share/create semantics: `FileShareMode`, `FileCreationDisposition`, `NTFileCreationDisposition`.
  - Flags/options: `FileFlagOrAttribute`, `NTCreateOptions`, `FileSQSFlag`, `GetFinalPathFlag`.
  - `GetFinalPathNameByHandle(...)` dynamic buffer loop using `stringbuffer.NewWString()`.
  - `NullHandle` constant (`0`), distinct from `windows.InvalidHandle`.
- **Dependencies:**
  - `golang.org/x/sys/windows` for handles and API calls.
  - `github.com/Microsoft/go-winio/internal/stringbuffer` for UTF-16 buffer management.
  - Generated companion `zsyscall_windows.go`.
- **Integration role:** Central compatibility layer that normalizes Windows constants and syscall signatures for higher-level `go-winio` components (containers/virtualization plumbing in Moby on Windows).
- **Risks:**
  - `GetFinalPathNameByHandle` has an explicit TODO: potential non-terminating resize loop if API keeps returning same/larger size.
  - Many raw bitmask constants; misuse/invalid combinations can cause subtle permission/open failures.
  - `NullHandle` vs `InvalidHandle` confusion risk during caller checks.
- **Study notes:**
  - Treat this as the canonical constant map for Win32/NT file open semantics.
  - Cross-check any new flag usage against linked Microsoft docs in comments; naming intentionally mirrors Win32 headers.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/internal/fs/security.go`
- **Purpose:** Defines Windows impersonation level enum values for security QoS usage.
- **Important symbols/config:**
  - `SecurityImpersonationLevel` (`int32`).
  - Enum values: `SecurityAnonymous`, `SecurityIdentification`, `SecurityImpersonation`, `SecurityDelegation`.
- **Dependencies:** None directly; referenced by `fs.go` when building `SECURITY_*` SQOS flags (`<< 16` encoding).
- **Integration role:** Typed bridge from semantic impersonation levels to file open security flags.
- **Risks:** Numeric coupling with Win32 constants must remain exact; wrong values alter token impersonation behavior.
- **Study notes:** Small but security-sensitive; changing underlying type or values would break ABI expectations.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/internal/fs/zsyscall_windows.go`
- **Purpose:** Generated Windows syscall binding implementation for `CreateFileW`.
- **Important symbols/config:**
  - Build tag `windows`.
  - `modkernel32` / `procCreateFileW` lazy loading.
  - Public wrapper `CreateFile(...)` converts Go string to UTF-16 pointer.
  - Internal `_CreateFile(...)` invokes `syscall.SyscallN`.
  - `errnoErr` common error boxing (`ERROR_IO_PENDING`, `EINVAL`).
- **Dependencies:**
  - `syscall`, `unsafe`.
  - `golang.org/x/sys/windows`.
  - Generated from `mkwinsyscall` directive in `fs.go`.
- **Integration role:** Low-level FFI glue backing the declared syscall API used by `fs.go` consumers.
- **Risks:**
  - Generated file should not be hand-edited; drift must be fixed at generator/source level.
  - Error mapping behavior (`e==0 -> EINVAL`) is generator convention; callers must rely on handle validity checks.
- **Study notes:**
  - Regenerate via `go generate` in package when signatures change.
  - Investigate both return handle and error path; Windows invalid-handle sentinel is the primary failure trigger.

