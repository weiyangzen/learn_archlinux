# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/homedir/homedir_windows.go

Source group: `group-035766-407567d2c4f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/homedir/homedir.go`
- **Purpose**: Cross-platform XDG base-dir helpers for data/cache paths with sensible fallbacks.
- **Important symbols/config**:
  - `GetDataHome()`: `XDG_DATA_HOME` or `$HOME/.local/share`.
  - `GetCacheHome()`: `XDG_CACHE_HOME` or `$HOME/.cache`.
  - Depends on package-level `Get()` (OS-specific implementation).
- **Dependencies**: `os.Getenv`, `filepath.Join`, local `Get()`, standard `errors`.
- **Integration role**: Shared utility layer for storage code that needs stable per-user locations without duplicating XDG fallback logic.
- **Risks**:
  - If both XDG var and home resolution fail, callers must handle returned error.
  - No path validation beyond non-empty env var; malformed env values propagate.
- **Study notes**:
  - Behavior is strictly “env first, fallback second”.
  - Error strings are explicit and useful for troubleshooting missing user context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/homedir/homedir_unix.go`
- **Purpose**: Unix-specific home/config/runtime directory resolution with rootless safety checks and runtime-dir sticky-bit support.
- **Important symbols/config**:
  - Build tag: `//go:build !windows`.
  - `Key() -> "HOME"`, `Get()` via `unshare.HomeDir()`.
  - `GetConfigHome()`: `XDG_CONFIG_HOME` else resolved `$HOME/.config`, `sync.Once` cached.
  - `GetRuntimeDir()`: `XDG_RUNTIME_DIR` else `/run/user/<uid>` else `$TMPDIR/storage-run-<uid>`, ownership and permission checks, `sync.Once` cached.
  - `StickRuntimeDirContents(files)`: sets sticky bit on files under runtime dir only.
  - `isWriteableOnlyByOwner(perm)` enforces owner-only write semantics.
- **Dependencies**:
  - `go.podman.io/storage/pkg/unshare` (rootless UID/home behavior).
  - `github.com/sirupsen/logrus` for debug logging on mkdir failures.
  - Unix metadata via `syscall.Stat_t`, plus `os`, `filepath`, `sync`, `strconv`, `strings`.
- **Integration role**: Security-sensitive path selection for rootless storage/runtime artifacts; centralizes directory trust policy.
- **Risks**:
  - `sync.Once` means env/path state is frozen after first call; later env changes are ignored.
  - `GetConfigHome()` ignores `MkdirAll` error (`_ = os.MkdirAll`), so later failures surface indirectly.
  - Prefix check in `StickRuntimeDirContents` is lexical; symlink/canonicalization edge cases can still be subtle.
  - Ownership check relies on `Stat_t` casting and local FS semantics.
- **Study notes**:
  - This file encodes trust model: “must be owned by effective user and not group/world writable”.
  - Rootless fallback order is deterministic and prefers standard XDG runtime locations first.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/homedir/homedir_windows.go`
- **Purpose**: Windows-specific equivalents for home/config/runtime helpers with simplified behavior.
- **Important symbols/config**:
  - `Key() -> "USERPROFILE"`.
  - `Get()`: `USERPROFILE` first, then `os.UserHomeDir()`.
  - `GetConfigHome()`: `<home>/.config`.
  - `GetRuntimeDir()`: `<GetDataHome()>/containers/storage`.
  - `GetShortcutString() -> "%USERPROFILE%"`.
  - `StickRuntimeDirContents()` is a no-op.
- **Dependencies**: `os`, `filepath`, plus shared `GetDataHome()` from `homedir.go`.
- **Integration role**: Keeps API parity with Unix while adapting to Windows env conventions.
- **Risks**:
  - Uses Unix-like `.config` convention on Windows (intentional for app consistency, but non-native).
  - Runtime-dir semantics differ from Unix (no sticky-bit logic, no ownership checks here).
- **Study notes**:
  - Design prioritizes compatibility with upstream storage layout over strict Windows-native folder conventions.
  - `%USERPROFILE%` shortcut string warning suggests care when passing through format functions.

