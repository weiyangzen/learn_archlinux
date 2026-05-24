# Research: sources/virtualization-containers/runc/libcontainer/exeseal/cloned_binary_linux.go

Source group: `group-037037-f271870e22ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cloned_binary_linux.go`

**Purpose**
Implements executable cloning/sealing primitives used to protect `runc` execution paths from `/proc`-based binary replacement attacks (CVE-2019-5736), with layered fallbacks for different kernel/filesystem capabilities.

**Important symbols / configuration**
- `type SealFunc func(**os.File) error`: sealing strategy abstraction that may replace the file handle.
- `isExecutable(*os.File) bool`: checks `X_OK` via `faccessat(AT_EMPTY_PATH)` then `/proc/self/fd/<n>` fallback.
- `baseMemfdSeals`: `F_SEAL_SEAL|F_SEAL_SHRINK|F_SEAL_GROW|F_SEAL_WRITE` baseline integrity set.
- `sealMemfd`: applies `chmod 0511`, opportunistic `F_SEAL_EXEC` (Linux 6.3+), then base seals.
- `Memfd`: creates executable memfd via `system.ExecutableMemfd(..., MFD_ALLOW_SEALING|MFD_CLOEXEC)`.
- `otmpfile` / `mktemp`: fallback temp file creation paths, enforcing unlinked (`nlink==0`) files.
- `getSealableFile`: fallback order `memfd -> O_TMPFILE -> classic temp`, across candidate dirs (`tmpDir`, `os.TempDir`, `/tmp`, `.`, `/bin`, `/`), with noexec filtering.
- `CloneBinary`: copies source bytes and validates exact size before sealing.
- `IsCloned`: verifies memfd seals with `F_GET_SEALS`.
- `CloneSelfExe`: prefers `sealedOverlayfs("/proc/self/exe", tmpDir)` for zero-copy; falls back to `CloneBinary`.
- `IsSelfExeCloned`: checks current `/proc/self/exe` sealing status.

**Dependencies**
- Stdlib: `os`, `io`, `fmt`, `errors`, `strconv`.
- Syscalls: `golang.org/x/sys/unix`.
- Internal runc: `internal/pathrs`, `libcontainer/system`.
- Logging: `github.com/sirupsen/logrus`.

**Integration role**
Core runtime hardening path for `runc init` binary handoff: produces a safe executable FD that is difficult for container-side processes to exploit via procfs magic links.

**Risks / edge cases**
- `isExecutable` may return true on syscall-check failure (“assume executable”), deferring failure to exec time.
- Non-memfd clones (O_TMPFILE/mktemp) cannot be fully proven safe by `IsCloned`.
- Fallback dirs may be unwritable/noexec in hardened hosts; final failure is explicit.
- `F_SEAL_EXEC` is best-effort only; security baseline depends on base seals.

**Study notes**
- Clear compatibility strategy across kernel eras (3.11/3.17/6.3 features).
- Good pattern: verify unlink state with `nlink==0` and enforce copy-size equality.
- `SealFunc` mutating `**os.File` is intentional for reopening with `O_PATH`.

---

### `doc.go`

**Purpose**
Package-level doc stub: defines `exeseal` as the module providing `/proc/self/exe` sealing protections against CVE-2019-5736-style attacks.

**Important symbols / configuration**
- Package declaration only; no runtime symbols.

**Dependencies**
- None beyond package compilation context.

**Integration role**
Documentation anchor for Go package tooling and source navigation.

**Risks / edge cases**
- Minimal doc; does not describe fallback matrix or verification limits.

**Study notes**
- Useful starting pointer, but real behavior is in `cloned_binary_linux.go` and `overlayfs_linux.go`.

---

### `overlayfs_linux.go`

**Purpose**
Implements zero-copy sealing of `/proc/self/exe` via internally created read-only overlayfs, aiming to avoid memfd copy overhead while preventing bind-mount “unwrap” issues.

**Important symbols / configuration**
- `fsopen` / `fsmount`: wrappers around new mount API syscalls, always forcing `*_CLOEXEC`.
- `escapeOverlayLowerDir`: escapes `\` and `:` for overlay `lowerdir` option encoding.
- `sealedOverlayfs(binPath, tmpDir)`:
  - `fsopen("overlay", ...)` early capability probe.
  - Resolves real path from `/proc/self/exe` via `readlink`.
  - Builds `lowerdir` as `<binary-dir>:<dummy-dir>` (dummy from `tmpDir`) for lower-only mode.
  - Opportunistically disables `xino` to reduce spurious dmesg noise.
  - Creates overlay superblock and readonly mount with `MS_RDONLY|MS_NODEV|MS_NOSUID`.
  - Opens target binary from overlay via `utils.Openat(..., O_PATH|O_NOFOLLOW|O_CLOEXEC)`.

**Dependencies**
- Stdlib: `os`, `fmt`, `filepath`, `runtime`, `strings`.
- Syscalls: `golang.org/x/sys/unix` (fsopen/fsmount/fsconfig API).
- Internal runc: `libcontainer/utils` (`Openat`).

**Integration role**
Primary fast path used by `CloneSelfExe`; if successful, avoids full binary copy and reduces startup cost.

**Risks / edge cases**
- Requires privileged context and kernel support for overlayfs + fsopen API.
- Rootless path intentionally unsupported here (noted TODO).
- Does not cryptographically/statistically confirm opened overlay file equals original exe; relies on threat model argument in comments.
- Overlay option/path escaping correctness is security-relevant.

**Study notes**
- Strong example of modern mount API use for security hardening.
- Performance/security tradeoff is explicit: overlayfs fast path vs memfd-copy fallback.


