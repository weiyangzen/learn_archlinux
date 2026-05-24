# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/chown/chown_windows.go

Source group: `group-027911-23966c42f527`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/chown/chown.go`

**Purpose**
- Defines `DangerousHostPath(path string) (bool, error)` to gate host-path ownership changes against a denylist of critical system paths.

**Important symbols / configuration**
- `excludePaths` hardcoded map includes `/`, core system dirs (`/etc`, `/usr`, `/var`, etc.), and sensitive files like `/etc/passwd` and `/etc/shadow`.
- Dynamically extends denylist with:
  - Current home from `homedir.Get()`
  - `SUDO_USER`’s home via `user.Lookup`
- Path normalization flow:
  - `filepath.Abs(path)`
  - `filepath.EvalSymlinks(absPath)`
  - Exact-path match against `excludePaths`.

**Dependencies**
- Stdlib: `os`, `os/user`, `path/filepath`
- External: `go.podman.io/storage/pkg/homedir`

**Integration role**
- Safety precheck used before actual chown operations (called by Unix implementation) to prevent destructive ownership mutations on host-critical locations.

**Risks / edge cases**
- Exact-match logic only; subpaths under excluded roots are not blocked unless exactly listed.
- `EvalSymlinks` failure returns dangerous=true with error, effectively fail-closed.
- Behavior depends on runtime env (`SUDO_USER`, resolved home directory).

**Study notes**
- Key design choice is conservative fail-closed on resolution errors.
- Review whether policy intends to block only exact roots or entire trees beneath them.

---

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/chown/chown_unix.go`

**Purpose**
- Implements Unix `ChangeHostPathOwnership(path, recursive, uid, gid)` for volume ownership remapping (notably Podman/Buildah `:U` volume semantics).

**Important symbols / behavior**
- Calls `DangerousHostPath` first; aborts with explicit manual `chown -R` guidance if blocked.
- Recursive mode:
  - `filepath.Walk(path, func(...))`
  - Reads current ownership from `f.Sys().(*syscall.Stat_t)`
  - Uses `os.Lchown` only when UID/GID differ.
- Non-recursive mode:
  - `os.Lstat(path)` + same UID/GID comparison + conditional `os.Lchown`.

**Dependencies**
- Stdlib: `fmt`, `os`, `path/filepath`, `syscall`
- Internal package dependency: `DangerousHostPath` from same package.

**Integration role**
- Main functional path for host filesystem ownership updates on non-Windows platforms.
- Avoids unnecessary syscall churn by comparing existing owner/group before chown.

**Risks / edge cases**
- Uses `filepath.Walk` (not WalkDir); potential performance impact on very large trees.
- Type assertion `f.Sys().(*syscall.Stat_t)` is marked `//nolint:errcheck`; could panic on unexpected fileinfo implementations.
- Recursive walk follows walk semantics for errors from inaccessible entries (propagates and aborts operation).
- `Lchown` changes symlink ownership itself (not target), which is intentional but security-relevant.

**Study notes**
- Error wrapping is consistent and actionable.
- Safety policy is delegated entirely to `DangerousHostPath`; this file assumes that check is sufficient.

---

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/chown/chown_windows.go`

**Purpose**
- Windows stub for `ChangeHostPathOwnership`, explicitly unsupported.

**Important symbols / behavior**
- Returns `errors.New("windows not supported")` unconditionally.

**Dependencies**
- Stdlib: `errors`

**Integration role**
- Platform-specific compile target complementing Unix implementation; keeps API surface consistent across OSes.

**Risks / edge cases**
- Callers must handle unsupported-platform error path cleanly.
- No-op behavior is explicit (not silent), which is safer for operational visibility.

**Study notes**
- Presence of separate Unix/Windows files indicates build-tag/platform split architecture; check callers for OS-conditional UX/messages.

