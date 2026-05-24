# Research: sources/virtualization-containers/moby/pkg/homedir/homedir_others.go

Source group: `group-032788-445f7c0cd296`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/pkg/homedir/homedir.go`
- **Purpose**: Provides cross-platform `Get()` to resolve the current user’s home directory, preferring `os.UserHomeDir()` and adding a non-Windows fallback.
- **Important symbols/configuration**:
  - `Get() string`: main API.
  - Conditional fallback: `runtime.GOOS != "windows"` then `user.Current()` for NSS-backed lookup.
  - Commented build/runtime caveat: static+cgo+glibc may require `osusergo` tag choices depending on NSS needs.
- **Dependencies**: `os`, `os/user`, `runtime` (stdlib only).
- **Integration role**: Base primitive used by Linux helpers (`GetDataHome`, `GetConfigHome`, etc.) when XDG vars are missing.
- **Risks**:
  - Returns empty string on total failure; callers must validate.
  - Behavior depends on env/cgo/osusergo/NSS setup; can vary by build/runtime environment.
- **Study notes**:
  - API intentionally avoids error return for simplicity; downstream functions wrap with explicit errors where needed.
  - Windows path handling intentionally avoids `user.Current()` fallback here.

### `sources/virtualization-containers/moby/pkg/homedir/homedir_linux.go`
- **Purpose**: Linux-only XDG/home helpers and sticky-bit protection for runtime-dir files.
- **Important symbols/configuration**:
  - `GetRuntimeDir()`: returns `XDG_RUNTIME_DIR` or error.
  - `StickRuntimeDirContents(files []string)`: marks files under runtime dir sticky (`os.ModeSticky`), returns list of modified absolute paths.
  - `GetDataHome()`: `XDG_DATA_HOME` else `$HOME/.local/share`.
  - `GetConfigHome()`: `XDG_CONFIG_HOME` else `$HOME/.config`.
  - `GetLibHome()`: `$HOME/.local/lib`.
  - `GetLibexecHome()`: `$HOME/.local/libexec`.
  - Internal `stick(f string)` does `Stat` + `Chmod(mode|sticky)`.
- **Dependencies**: `errors`, `os`, `path/filepath`, `strings`; plus package-local `Get()`.
- **Integration role**:
  - Encapsulates XDG spec defaults for Linux callers.
  - Helps long-lived runtime artifacts survive cleanup policies in `XDG_RUNTIME_DIR`.
- **Risks**:
  - `strings.HasPrefix(f, runtimeDir+"/")` is lexical; symlink/canonicalization edge cases may bypass intended directory-boundary checks.
  - Uses `filepath.Abs` but not `EvalSymlinks`; path traversal via symlinked paths may behave unexpectedly.
  - Sticky-bit set requires filesystem/permission support; partial success returns already-sticked list plus error.
  - If `XDG_RUNTIME_DIR` unset, `StickRuntimeDirContents` silently no-ops (documented), which can hide config issues.
- **Study notes**:
  - Error semantics differ by function: strict for getters, lenient for `StickRuntimeDirContents` when runtime dir missing.
  - Returned XDG paths are not validated for existence/permissions.

### `sources/virtualization-containers/moby/pkg/homedir/homedir_others.go`
- **Purpose**: Non-Linux stubs for API compatibility.
- **Important symbols/configuration**:
  - Build tag: `//go:build !linux`.
  - All Linux-specific helpers return explicit “not supported on this system” errors.
- **Dependencies**: `errors` only.
- **Integration role**: Preserves compile-time interface across platforms while making unsupported behavior explicit at runtime.
- **Risks**:
  - Cross-platform callers must handle these errors; assuming Linux semantics will break on other OSes.
- **Study notes**:
  - `Get()` remains available cross-platform from `homedir.go`; only XDG/lib* helpers are gated.

### `sources/virtualization-containers/moby/pkg/homedir/homedir_test.go`
- **Purpose**: Basic contract test for `Get()`.
- **Important symbols/configuration**:
  - `TestGet`: asserts non-empty and absolute path.
- **Dependencies**: `testing`, `path/filepath`.
- **Integration role**: Guards minimal invariants expected by downstream path-join logic.
- **Risks**:
  - Coverage is shallow: no env-var override cases, no Linux helper tests, no non-Linux stub behavior checks, no sticky-bit behavior tests.
- **Study notes**:
  - Test encodes an assumption that `Get()` should always produce absolute paths in test environments.

