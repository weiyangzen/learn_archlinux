# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/rootless/rootless.go

Source group: `group-035686-55d46899e6a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/rootless/rootless.go`

**Purpose**
- Provides a single helper, `GetRootlessEUID()`, to determine the “real” effective UID for rootless container workflows.
- Handles the Podman rootless case where process `geteuid()` becomes `0` inside a user namespace, but the user is still unprivileged outside it.

**Important symbols / configuration**
- `GetRootlessEUID() int`
  - Reads env var `_CONTAINERS_ROOTLESS_UID`.
  - If set, parses it via `strconv.Atoi` and returns that value.
  - Otherwise falls back to `os.Geteuid()`.
- `_CONTAINERS_ROOTLESS_UID`
  - Contract: set by Podman when entering rootless user namespace to preserve caller’s original host UID.

**Dependencies**
- Standard library only:
  - `os` (`Getenv`, `Geteuid`)
  - `strconv` (`Atoi`)

**Integration role**
- Acts as a guard against incorrect root detection in rootless mode.
- Intended for call sites choosing paths/behavior based on privilege (e.g., avoiding writes to system paths like `/var` when caller is actually non-root).
- Small internal utility likely reused across image/storage logic that must be namespace-aware.

**Risks / edge cases**
- Parse errors from `Atoi` are ignored; malformed env value silently returns `0` (interpreted as root), which can cause incorrect privileged-path decisions.
- Trusts environment variable contents; if externally manipulated, behavior can be spoofed.
- Returns plain `int` without signaling validity/source, so callers cannot distinguish fallback vs env-derived UID.

**Study notes**
- This function encodes an important rootless invariant: “namespace-root is not host-root.”
- When auditing related code, check whether callers assume `0 == truly privileged`.
- Useful follow-up: find all usages of `GetRootlessEUID()` and verify they handle `0` safely and do not rely on ignored parse errors.

