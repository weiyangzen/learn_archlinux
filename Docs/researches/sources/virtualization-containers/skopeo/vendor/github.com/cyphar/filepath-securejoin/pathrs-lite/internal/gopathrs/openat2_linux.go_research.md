# Research: sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/openat2_linux.go

Source group: `group-037281-d69e15360434`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/doc.go`
- **Purpose**: Package declaration and scope statement for `gopathrs`, a Linux-only, pure-Go subset of `libpathrs` behavior.
- **Important symbols/config**: `//go:build linux`; package-level doc linking to upstream `libpathrs`.
- **Dependencies**: None in code; conceptual dependency on `libpathrs` API model.
- **Integration role**: Entry-point documentation for the internal resolver package used by `pathrs-lite`.
- **Risks**: “Less complete” warning implies behavioral gaps vs upstream C library; callers must not assume full parity.
- **Study notes**: Treat this package as compatibility/security-focused plumbing, not a general filesystem helper.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/lookup_linux.go`
- **Purpose**: Core secure path traversal inside a fixed root, including full lookup and partial lookup semantics similar to `openat2(..., RESOLVE_IN_ROOT)`.
- **Important symbols/config**:
  - `PartialLookupInRoot`, `completeLookupInRoot`, `lookupInRoot`.
  - `symlinkStack`/`symlinkStackEntry` emulate openat2 dangling-symlink partial-return behavior.
  - `consts.MaxSymlinkLimit` loop guard (`ELOOP`).
  - Linux-only behavior with fallback logic: prefer `lookupOpenat2`, otherwise O_PATH walk.
- **Dependencies**:
  - `golang.org/x/sys/unix` (flags/errors/syscalls).
  - Internal modules: `fd` (dup/open/readlink helpers), `linux` (feature detection), `procfs` (fd-path verification/reopen), `gocompat` (slice utils), `consts`.
- **Integration role**: Security-critical primitive used by open/mkdir flows to resolve untrusted paths relative to trusted root handles.
- **Risks**:
  - Complex state machine around symlink stack; internal consistency errors trigger “broken symlink stack”.
  - Fallback path differs from kernel `openat2`; comments explicitly warn about downgrade-attack concerns.
  - Race-sensitive checks (`..` handling and root-move verification) rely on `/proc/self/fd` correctness.
- **Study notes**:
  - Key invariant: traversal never trusts lexical path alone; FD-based walking + selective procfs checks enforce root confinement.
  - Partial mode intentionally returns deepest existing handle plus remaining path for mkdir-style continuation.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/mkdir_linux.go`
- **Purpose**: Secure `mkdir -p` equivalent rooted at an FD, returning a handle to the resulting directory.
- **Important symbols/config**:
  - `ErrInvalidMode`, `modePermExt`, `toUnixMode`.
  - `MkdirAllHandle(root, unsafePath, mode)`.
  - Rejects file-type/unknown mode bits and explicitly rejects suid/sgid usage for mkdir.
  - Rejects unresolved `..` in yet-to-be-created suffix.
- **Dependencies**:
  - Reuses lookup path: `PartialLookupInRoot`.
  - `fd.IsDeadInode` for deletion-race detection.
  - `procfs.ReopenFd` ensures usable directory handle.
  - `linux.HasOpenat2` to choose hardened open strategy after creation.
- **Integration role**: Directory creation companion to secure open/lookup, optimized for “create then immediately use” workflows.
- **Risks**:
  - Acknowledge unavoidable race on final directory replacement between mkdir/open.
  - Mode/owner verification intentionally omitted due filesystem/ACL/mount variability (tradeoff: fewer false alarms, less strict attestation).
  - `..` in uncreated tail is unsupported by design.
- **Study notes**:
  - Pattern is: resolve existing prefix safely, then create remaining components one by one with no symlink following.
  - Returns opened final directory handle, reducing extra lookup race window.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/open_linux.go`
- **Purpose**: Public-ish wrapper to open a path within root FD using secure full lookup.
- **Important symbols/config**: `OpenatInRoot(root, unsafePath)`; wraps failures as `os.PathError` with `Op: "securejoin.OpenInRoot"`.
- **Dependencies**: `completeLookupInRoot` from lookup module; `os` for handle/error typing.
- **Integration role**: Minimal API surface for consumers needing secure root-relative open semantics.
- **Risks**: Behavior inherits all resolver semantics/limits; wrapper itself adds little logic besides error shaping.
- **Study notes**: This is the clean call site to trace when auditing external package use of secure lookup.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/openat2_linux.go`
- **Purpose**: `openat2`-based fast path for full and partial lookup, with fallback-facing helper behavior.
- **Important symbols/config**:
  - `openat2(dir, path, how)` helper wraps `fd.Openat2`.
  - If `RESOLVE_IN_ROOT` is used, attempts to rename returned `*os.File` via `/proc/self/fd` readlink + `fd.DupWithName`.
  - `lookupOpenat2` chooses full vs partial path.
  - `partialLookupOpenat2` does reverse prefix search (linear today; TODO notes binary-search optimization).
- **Dependencies**:
  - `unix.OpenHow`, resolve flags (`RESOLVE_IN_ROOT`, `RESOLVE_NO_MAGICLINKS`, etc.).
  - `fd` and `pathrs-lite/procfs` (note: this file imports exported `pathrs-lite/procfs`, unlike `internal/procfs` elsewhere).
- **Integration role**: Preferred resolver path when kernel supports `openat2`; supplies safer kernel-enforced confinement.
- **Risks**:
  - Partial lookup is currently linear in number of separators; performance could degrade for very long paths.
  - Name-fixup via dup/close is best-effort (`ProcSelfFdReadlink` failure does not hard-fail, by design).
- **Study notes**:
  - Error handling distinguishes “path missing/not-dir” (`ENOENT`/`ENOTDIR`) from other syscall failures.
  - Returning a duplicated root FD when nothing opens prevents accidental closure of caller-owned root handle.

