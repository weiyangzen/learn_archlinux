# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/directory/explicitfilepath/path.go

Source group: `group-035663-773d07287e3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/directory/explicitfilepath/path.go`

**Purpose**
- Provides strict path canonicalization for image-related identity/policy logic.
- Main goal: convert an input path into an absolute, symlink-free, cleaned path.
- Allows one special case: final path component may be missing, as long as parent resolves fully.

**Important symbols / behavior**
- `ResolvePathToFullyExplicit(path string) (string, error)`
  - Checks existence via `fileutils.Lexists` (lstat-style, symlink-aware).
  - If full path exists: resolves with `resolveExistingPathToFullyExplicit`.
  - If missing (`os.IsNotExist`): splits into `parent,file`, resolves parent, rejoins with final component.
  - Rejects rare `file == "." || file == ".."` case to avoid returning unsafe/special terminal components.
  - Verifies post-join path is already clean (`filepath.Clean` must be no-op), else returns internal inconsistency error.
- `resolveExistingPathToFullyExplicit(path string) (string, error)`
  - `filepath.Abs` -> `filepath.EvalSymlinks` -> `filepath.Clean`.
  - Requires all path components to exist.

**Dependencies**
- Stdlib: `fmt`, `os`, `path/filepath`.
- External: `go.podman.io/storage/pkg/fileutils` (`Lexists`).
- No configuration knobs or env-driven behavior in this file.

**Integration role**
- Utility layer for callers that need stable filesystem identity strings (comment mentions `types.ImageReference.PolicyConfigurationIdentity` usage intent).
- Helps avoid ambiguity from relative paths, symlinks, and dot segments when building policy/security-relevant identifiers.

**Risks / edge cases**
- TOCTOU/race windows: comments explicitly acknowledge rare filesystem races between checks and resolution.
- Parent resolution for missing final component can still fail if parent is inaccessible or changes concurrently.
- `filepath.EvalSymlinks` hard-fails on unresolved links; caller must handle errors.
- Platform-specific path semantics are inherited from Go `filepath` implementation.

**Study notes**
- Distinction between “path exists” vs “final component may be missing” is central.
- Defensive checks against trailing `.`/`..` and post-join clean mismatch indicate security/correctness hardening.
- Good example of canonicalization designed for identity comparison rather than simple display/use paths.

