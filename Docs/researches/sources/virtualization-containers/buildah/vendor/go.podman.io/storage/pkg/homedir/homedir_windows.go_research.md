# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/homedir/homedir_windows.go

Source group: `group-028037-a2ceb6697a60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/homedir/homedir.go`

- **Purpose**: Provides XDG base-directory helpers for data/cache paths with fallback behavior.
- **Important symbols/config**:
- `GetDataHome()`: returns `XDG_DATA_HOME`, else `$HOME/.local/share`, else error.
- `GetCacheHome()`: returns `XDG_CACHE_HOME`, else `$HOME/.cache`, else error.
- **Dependencies**: `os.Getenv`, `filepath.Join`, local `Get()` (platform-specific home resolution), `errors.New`.
- **Integration role**: Shared cross-platform entry points used by storage code to pick default persistent and cache locations.
- **Risks**:
- Returns env values as-is (no normalization or permission validation).
- Failure path depends on `Get()` returning non-empty; behavior can vary by platform/backend implementation.
- **Study notes**:
- This file is intentionally minimal and delegates trust/security checks to OS-specific implementations.
- XDG fallback logic aligns with freedesktop defaults.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/homedir/homedir_unix.go`

- **Purpose**: Unix implementation of home/config/runtime directory handling, including rootless-safe runtime directory selection and sticky-bit protection for runtime files.
- **Important symbols/config**:
- Build tag: `//go:build !windows`.
- `Key()` returns `HOME`.
- `Get()` uses `unshare.HomeDir()` (not raw env only).
- `GetConfigHome()`:
- Checks `XDG_CONFIG_HOME`; otherwise resolves symlinks on home, creates `~/.config` with `0700`, verifies ownership (`Stat_t.Uid == euid`).
- Uses `sync.Once` cache: `rootlessConfigHomeDirOnce`, `rootlessConfigHomeDir`, error cache.
- `GetRuntimeDir()`:
- Prefers `XDG_RUNTIME_DIR` (resolved via `EvalSymlinks`).
- Fallback order: `/run/user/<rootlessUID>` then `${TMPDIR}/storage-run-<rootlessUID>`.
- Validates ownership and restrictive perms via `isWriteableOnlyByOwner` (`perm&0722 == 0700`).
- Uses `sync.Once` cache for runtime dir result.
- `StickRuntimeDirContents(files)` sets sticky bit on files under resolved runtime dir only.
- **Dependencies**: `go.podman.io/storage/pkg/unshare`, `syscall.Stat_t`, `sync.Once`, `logrus` debug logging, `filepath`/`os` primitives.
- **Integration role**: Core for rootless/container runtime path safety on Unix; prevents unsafe shared runtime dirs and helps preserve runtime artifacts from cleanup.
- **Risks**:
- `sync.Once` means env/path changes after first call are ignored for process lifetime.
- Type assertions to `*syscall.Stat_t` are Unix-specific and assume expected stat backend.
- Prefix check in `StickRuntimeDirContents` is string-based after `Abs`; symlink edge cases are only partially mitigated.
- Sticky-bit chmod may fail on filesystems/mounts not supporting expected mode semantics.
- **Study notes**:
- Security posture is ownership+permission gating, not just existence checks.
- Rootless UID source is `unshare.GetRootlessUID()`, important for user-namespace behavior.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/homedir/homedir_windows.go`

- **Purpose**: Windows-specific homedir/config/runtime helpers with simpler semantics and Unix compatibility fallbacks where needed.
- **Important symbols/config**:
- `Key()` returns `USERPROFILE`.
- `Get()` uses `%USERPROFILE%`, then `os.UserHomeDir()`.
- `GetConfigHome()` returns `<home>/.config` (compat path, not native AppData pattern).
- `GetShortcutString()` returns `%USERPROFILE%`.
- `StickRuntimeDirContents()` is a no-op.
- `GetRuntimeDir()` derives from `GetDataHome()` -> `<data>/containers/storage`.
- **Dependencies**: `os`, `filepath`, shared `GetDataHome()` from common file.
- **Integration role**: Enables shared storage code to run on Windows without Unix permission/sticky-bit assumptions.
- **Risks**:
- Uses `.config` and XDG-style data roots, which may diverge from typical Windows conventions.
- No ownership/permission validation equivalent to Unix runtime-dir hardening.
- **Study notes**:
- Design prioritizes API parity across platforms over strict native Windows directory idioms.

