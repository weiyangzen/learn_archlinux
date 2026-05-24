# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/directory/explicitfilepath/path.go

Source group: `group-037473-72ea38826a4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/directory/explicitfilepath/path.go`

**Purpose**
- Provides path canonicalization helpers that convert a user-supplied path into a fully explicit filesystem path: absolute, symlink-resolved, and cleaned.
- Supports one special case: the final path component may be missing (useful when referring to a path to be created), while requiring parent components to resolve fully.

**Important symbols / behavior**
- `ResolvePathToFullyExplicit(path string) (string, error)`
  - First checks existence with `fileutils.Lexists` (lstat-like semantics, includes symlinks).
  - If path exists: delegates to `resolveExistingPathToFullyExplicit`.
  - If missing: splits into `parent` + `file`, resolves parent fully, then rejoins.
  - Rejects missing terminal `"."` or `".."` with explicit error.
  - Performs sanity check that `filepath.Clean(resolvedPath) == resolvedPath` to ensure no residual dot segments.
- `resolveExistingPathToFullyExplicit(path string) (string, error)`
  - `filepath.Abs` -> `filepath.EvalSymlinks` -> `filepath.Clean`.
  - No special handling for non-existent final component; all components must resolve.

**Dependencies**
- Standard library:
  - `filepath` for split/join/clean/abs/symlink resolution.
  - `os` for `os.IsNotExist`.
  - `fmt` for structured errors.
- External:
  - `go.podman.io/storage/pkg/fileutils` (`Lexists`).

**Integration role**
- Utility for identity/policy-related path handling (noted in comment for image reference policy identity paths).
- Ensures consistent canonical path identity across relative inputs and symlink variations, which is important in security/policy matching logic.

**Risks / edge cases**
- TOCTOU race between `Lexists` and later resolution is acknowledged; behavior in races is not guaranteed.
- Missing `"."` / `".."` terminal component is treated as unexpected and errors out.
- Symlink resolution can fail on broken links or permission issues.
- Canonicalization depends on current working directory when input is relative (`Abs`), so caller context matters.

**Study notes**
- The helper intentionally separates “existing path” strict logic from “missing final component” logic.
- The extra post-`Join` clean-equality check is a defensive invariant check, useful for spotting internal path-normalization inconsistencies.
- This code is small but policy-sensitive: subtle path normalization differences could impact trust/policy decisions.

