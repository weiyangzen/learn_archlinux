# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/homedir/homedir_windows.go

Source group: `group-037574-02bceb445353`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/homedir/homedir.go`
- **Purpose**: Cross-platform helpers for XDG base data/cache directories with fallback to home-derived defaults.
- **Important symbols/config**:
  - `GetDataHome()`: returns `XDG_DATA_HOME` if set, else `$HOME/.local/share`, else error.
  - `GetCacheHome()`: returns `XDG_CACHE_HOME` if set, else `$HOME/.cache`, else error.
  - Uses `Get()` from platform-specific files as the home source.
- **Dependencies**: `os.Getenv`, `filepath.Join`, internal `Get()`, `errors.New`.
- **Integration role**: Provides predictable storage/cache roots for higher-level storage logic regardless of OS, while honoring XDG env overrides.
- **Risks/edge cases**:
  - If both env var and home resolution fail, callers must handle hard error.
  - No path validation beyond string presence; malformed env values propagate.
- **Study notes**:
  - This file is intentionally minimal and delegates OS-specific behavior to `Get()`.
  - Follows XDG fallback semantics directly in code paths.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/homedir/homedir_unix.go`
- **Purpose**: Unix implementation for home/config/runtime directory discovery, with rootless safety checks and runtime-dir hardening.
- **Important symbols/config**:
  - `Key()` -> `"HOME"`.
  - `Get()` -> `unshare.HomeDir()` (rootless-aware home lookup).
  - `GetConfigHome()`:
    - Prefers `XDG_CONFIG_HOME`.
    - Else resolves symlinks on home, uses `~/.config`, ensures dir exists (`0700`), verifies ownership via `syscall.Stat_t.Uid`.
    - Cached via `sync.Once` and package globals.
  - `GetRuntimeDir()`:
    - Prefers `XDG_RUNTIME_DIR` (resolved via `filepath.EvalSymlinks`).
    - Else tries `/run/user/<uid>`, then fallback `/tmp/storage-run-<uid>`.
    - Requires owned-by-euid and writable only by owner (`isWriteableOnlyByOwner` with mask check).
    - Cached via `sync.Once`.
  - `StickRuntimeDirContents(files)`:
    - For files under runtime dir only, sets sticky bit (`os.ModeSticky`) using `chmod`.
- **Dependencies**:
  - Stdlib: `os`, `filepath`, `syscall`, `sync`, `strconv`, `strings`, `fmt`.
  - External: `go.podman.io/storage/pkg/unshare`, `github.com/sirupsen/logrus`.
- **Integration role**:
  - Central Unix path policy for rootless container storage behavior (where runtime/config artifacts are placed and secured).
  - Protects against unsafe shared-writable runtime paths.
- **Risks/edge cases**:
  - `sync.Once` caches first result; env/path changes later in process lifetime are ignored.
  - Type assertion `st.Sys().(*syscall.Stat_t)` assumes Unix stat backend.
  - Symlink resolution failure in `GetConfigHome()` hard-fails.
  - `StickRuntimeDirContents` ignores runtime-dir lookup errors by returning `nil, nil`, which may hide environment issues.
- **Study notes**:
  - Security posture is ownership + permission gating, not just path existence.
  - Rootless UID from `unshare.GetRootlessUID()` is key for user namespace compatibility.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/homedir/homedir_windows.go`
- **Purpose**: Windows-specific homedir/config/runtime implementations with Unix-compatible API surface.
- **Important symbols/config**:
  - `Key()` -> `"USERPROFILE"`.
  - `Get()`:
    - Uses `%USERPROFILE%` first.
    - Falls back to `os.UserHomeDir()`.
  - `GetConfigHome()` -> `<home>/.config`.
  - `GetShortcutString()` -> `"%USERPROFILE%"`.
  - `StickRuntimeDirContents()` is a no-op.
  - `GetRuntimeDir()` -> `<data-home>/containers/storage` via `GetDataHome()`.
- **Dependencies**: `os`, `filepath`, shared `GetDataHome()` from base file.
- **Integration role**:
  - Keeps calling code portable by matching Unix function names/semantics where possible.
  - Defines a Windows runtime storage path rooted in data home.
- **Risks/edge cases**:
  - Uses Unix-style `.config` convention on Windows; may differ from native Windows config expectations.
  - No ownership/permission validation analogous to Unix runtime-dir checks.
- **Study notes**:
  - API compatibility appears prioritized over strict platform-native directory conventions.
  - Runtime dir logic is deterministic and simpler than Unix fallback chain.

