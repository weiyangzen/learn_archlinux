# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/rootless/rootless.go

Source group: `group-037496-f16fb071438c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/rootless/rootless.go`

### Purpose
Provides a single helper, `GetRootlessEUID()`, to return the *effective real user identity* for rootless container workflows where `os.Geteuid()` may misleadingly be `0` inside a user namespace.

### Important symbols / configuration
- `GetRootlessEUID() int`
  - Checks env var `_CONTAINERS_ROOTLESS_UID`.
  - If set, parses it with `strconv.Atoi` and returns that value.
  - Otherwise falls back to `os.Geteuid()`.
- `_CONTAINERS_ROOTLESS_UID`
  - Contract variable expected to be set by Podman/rootless setup to preserve original host UID before namespace switch.

### Dependencies
- Standard library only:
  - `os` (`Getenv`, `Geteuid`)
  - `strconv` (`Atoi`)

### Integration role
- Acts as a low-level identity normalization point for code that selects storage/config/runtime paths.
- Prevents rootless-in-userns processes (EUID 0 in namespace) from being treated as truly privileged host root, avoiding wrong path decisions like `/var/...` instead of user-scoped locations.

### Risks / caveats
- Parse errors from `Atoi` are ignored; malformed env value silently becomes `0`, potentially misclassifying user identity as root.
- Trusts environment input; if env is spoofed/mis-set, behavior can be incorrect.
- Returns `int` UID; no explicit validation for negative or out-of-range values.

### Study notes
- This is intentionally minimal and policy-free: it does not validate provenance of `_CONTAINERS_ROOTLESS_UID`, only consumes it.
- In auditing callers, prioritize places where UID drives filesystem path selection, permission checks, or rootless/rootful branching.

