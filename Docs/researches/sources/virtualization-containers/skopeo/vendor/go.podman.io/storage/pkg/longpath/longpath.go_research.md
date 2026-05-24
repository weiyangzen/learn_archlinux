# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/longpath/longpath.go

Source group: `group-037579-11fb477f3162`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/longpath/longpath.go`

**Purpose**
- Provides a minimal Windows-specific helper for normalizing paths into extended-length form (`\\?\...`) to avoid Windows path-length/namespace issues.

**Important symbols / configuration**
- `const Prefix = "\\\\?\\"`
  - Canonical Windows extended-length prefix used by this package.
- `func AddPrefix(path string) string`
  - Idempotent prefixing helper:
    - If already prefixed with `\\?\`, returns unchanged.
    - If path starts with UNC prefix `\\`, rewrites to `\\?\UNC\...` form via `Prefix + "UNC" + path[1:]`.
    - Otherwise rewrites to `\\?\` + original path.

**Dependencies**
- Standard library only: `strings` (`HasPrefix` checks).
- No external config, no platform build tags in this file (platform semantics are implicit in behavior).

**Integration role**
- Utility layer likely called before filesystem operations in Windows code paths.
- Vendor location suggests this is shared infra code used by container/storage tooling (e.g., path handling in copied/imported storage content).

**Risks / edge cases**
- Pure string transformation: does not validate path correctness, existence, or reserved device rules.
- UNC rewrite assumes standard `\\server\share...` input; unusual or malformed UNC-like strings may still be transformed.
- Relative paths are prefixed as-is, which may not be meaningful for all Windows APIs expecting absolute extended paths.
- Non-Windows callers could still invoke it accidentally (no guard in function).

**Study notes**
- Function is intentionally narrow and idempotent, good for repeated call sites.
- UNC conversion detail (`\\` -> `\\?\UNC\`) is the key behavior to remember; it differs from local drive handling.
- If tracing path bugs, inspect whether callers pass already-clean absolute paths vs relative or mixed separators before `AddPrefix`.

