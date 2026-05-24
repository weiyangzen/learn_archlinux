# Research: sources/virtualization-containers/runc/internal/pathrs/mkdirall_pathrslite.go

Source group: `group-037027-134e4fb6bffb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/internal/pathrs/doc.go`
- **Purpose:** Declares `pathrs` as a compatibility wrapper layer around `filepath-securejoin`/`pathrs-lite`, intended to cover missing libpathrs features during migration.
- **Important symbols/configuration:** Package-level design intent only; no code symbols.
- **Dependencies:** Conceptually depends on `filepath-securejoin` and future libpathrs-backed builds.
- **Integration role:** Serves as module contract/documentation for callers in `runc/internal`.
- **Risks:** Migration intent is clear, but behavior guarantees are spread across implementation files; no explicit compatibility matrix here.
- **Study notes:** Treat this package as an adaptation boundary, not just utility helpers.

## `sources/virtualization-containers/runc/internal/pathrs/mkdirall.go`
- **Purpose:** Provides `MkdirAllParentInRoot` to create parent dirs safely and return `(parentDirFD, trailingName)` for controlled final inode creation.
- **Important symbols/configuration:** `MkdirAllParentInRoot(root *os.File, unsafePath string, mode os.FileMode)`; pre-normalizes with `hallucinateUnsafePath`; rejects empty/`/` trailing component.
- **Dependencies:** `filepath.Split`, `filepath.Join`, internal `MkdirAllInRoot`, internal `hallucinateUnsafePath`.
- **Integration role:** Used by creation flows (notably `CreateInRoot`) that need secure parent resolution plus explicit final open/create step.
- **Risks:** Caller must safely handle returned filename; comment explicitly warns trivial symlink-follow mistakes can reintroduce security bugs.
- **Study notes:** Key subtlety is hallucinating before splitting, so dangling-symlink path semantics match legacy expectations.

## `sources/virtualization-containers/runc/internal/pathrs/mkdirall_pathrslite.go`
- **Purpose:** Implements `MkdirAllInRoot` using `pathrs-lite` with race-resistant directory creation under a root handle.
- **Important symbols/configuration:** `MkdirAllInRoot`; validates mode bits (`mode&^0o7777` hard error); masks Linux-ignored bits (`mode&^0o1777`) with warning via `logrus`; wraps operation in `retryEAGAIN`.
- **Dependencies:** `github.com/cyphar/filepath-securejoin/pathrs-lite`, `logrus`, internal `hallucinateUnsafePath`, internal retry helper.
- **Integration role:** Core secure mkdir primitive for higher-level path/file creation in this package.
- **Risks:** Compatibility behavior around pre-scoped paths and `..` is nuanced; wrong caller assumptions may produce errors or surprising normalization.
- **Study notes:** This is where legacy `SecureJoin`-first callers are accommodated, so behavior is intentionally transitional.

## `sources/virtualization-containers/runc/internal/pathrs/path.go`
- **Purpose:** Houses lexical path utilities plus `hallucinateUnsafePath`, bridging legacy path semantics to safe `pathrs-lite` operations.
- **Important symbols/configuration:** `IsLexicallyInRoot`, `LexicallyCleanPath`, `LexicallyStripRoot`, `hallucinateUnsafePath`; lexical-only logic (not symlink-safe by itself).
- **Dependencies:** stdlib path/string ops; `securejoin.SecureJoin` for symlink/dangling-symlink-aware “hallucinated” target construction.
- **Integration role:** Normalization foundation used before secure handle operations (`MkdirAllInRoot`, parent-dir creation, etc.).
- **Risks:** Lexical helpers are unsafe if misused as security checks against live filesystem state; comments warn about symlink limitations.
- **Study notes:** `hallucinateUnsafePath` is central: strip-root -> `SecureJoin` -> strip-root again, preserving compatibility for already-root-scoped inputs.

## `sources/virtualization-containers/runc/internal/pathrs/path_test.go`
- **Purpose:** Validates lexical helper behavior across edge cases.
- **Important symbols/configuration:** Tests for `IsLexicallyInRoot`, `LexicallyCleanPath`, `LexicallyStripRoot` including trailing slashes, root path, tricky prefix collisions, and `..` cleanup cases.
- **Dependencies:** Go `testing` package only.
- **Integration role:** Regression safety net for path normalization logic used by secure operations.
- **Risks:** No direct tests for `hallucinateUnsafePath` behavior with real symlinks/dangling symlinks; those guarantees rely on upstream `SecureJoin` and integration tests elsewhere.
- **Study notes:** Test corpus documents intended lexical semantics better than comments alone.

## `sources/virtualization-containers/runc/internal/pathrs/procfs_pathrslite.go`
- **Purpose:** Wraps procfs opens with retry and safe reopen semantics for one-shot access with caller-chosen flags.
- **Important symbols/configuration:** `procOpenReopen`, `ProcSelfOpen`, `ProcPidOpen`, `ProcThreadSelfOpen`, `Reopen`; `ProcThreadSelfOpen` propagates `ProcThreadSelfCloser` and conditionally closes on error.
- **Dependencies:** `pathrs-lite` and `pathrs-lite/procfs`; internal `retryEAGAIN`, `retryEAGAIN2`.
- **Integration role:** Centralizes `/proc` access patterns used by runtime code needing robust handle reopening and EAGAIN tolerance.
- **Risks:** Resource-lifecycle complexity (handle close + optional thread-self closer) can leak or mis-handle thread state if callers ignore closer contract.
- **Study notes:** `procOpenReopen` abstracts the common open-then-reopen pattern; `ProcThreadSelfOpen` is the special-case API to study carefully.

## `sources/virtualization-containers/runc/internal/pathrs/retry.go`
- **Purpose:** Implements generic, deadline-based retries for transient `EAGAIN` from path-related syscalls/helpers.
- **Important symbols/configuration:** `retryDeadline = 2 * time.Millisecond`; `retryEAGAIN[T]`; `retryEAGAIN2[T1,T2]`; retries only when `errors.Is(err, unix.EAGAIN)`.
- **Dependencies:** `golang.org/x/sys/unix`, `time`, `errors`, `fmt`.
- **Integration role:** Shared resilience layer used by mkdir/open/procfs wrappers to smooth spurious race-related failures.
- **Risks:** Fixed 2ms deadline may be too short on heavily contended/slow systems; too long would hide real failure latency. Tradeoff is explicit but environment-sensitive.
- **Study notes:** Uses wall-clock deadline on top of underlying library retries, so it is a second-tier retry policy.

## `sources/virtualization-containers/runc/internal/pathrs/root_pathrslite.go`
- **Purpose:** Provides root-scoped open/create convenience wrappers with safer semantics.
- **Important symbols/configuration:** `OpenInRoot` (`OpenatInRoot` + `Reopen`); `CreateInRoot` (ensures parent dirs, then `openat` with forced `O_CREAT|O_NOFOLLOW`; caller may add `O_EXCL`; `fileMode` is `uint32` unix bits).
- **Dependencies:** `pathrs-lite`, `golang.org/x/sys/unix`, internal linux syscall wrapper `internal/linux.Openat`, internal `MkdirAllParentInRoot`.
- **Integration role:** High-level file access/creation API used by runtime code that must stay within a rootfs boundary.
- **Risks:** Security depends on correct handling of returned parent FD and trailing filename path assumptions; incorrect flags/mode expectations can still cause behavior surprises.
- **Study notes:** `CreateInRoot` intentionally mirrors libpathrs-style “safe parent + non-following final open” flow.

