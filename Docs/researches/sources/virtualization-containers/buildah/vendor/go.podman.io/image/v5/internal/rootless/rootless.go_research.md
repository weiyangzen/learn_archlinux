# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/rootless/rootless.go

Source group: `group-027965-019f613a8552`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/rootless/rootless.go`

**Purpose**
- Provides a rootless-aware effective UID helper: `GetRootlessEUID()`.
- Avoids incorrect privilege assumptions when a process is inside a user namespace where `geteuid()==0` but the real host user is non-root.

**Important symbols / configuration**
- `GetRootlessEUID() int`
  - Checks env var `_CONTAINERS_ROOTLESS_UID`.
  - If set, parses it with `strconv.Atoi` and returns that value.
  - Otherwise falls back to `os.Geteuid()`.
- Config contract: `_CONTAINERS_ROOTLESS_UID` must be set by container tooling (e.g., Podman) before namespace switch.

**Dependencies**
- Standard library only:
  - `os` (`Getenv`, `Geteuid`)
  - `strconv` (`Atoi`)

**Integration role**
- Acts as a low-level identity primitive for code choosing storage/runtime paths and privilege-sensitive behavior in rootless flows.
- Especially relevant for deciding between system paths (`/var/...`) vs per-user paths (home directory state).

**Risks / edge cases**
- Parse errors from `Atoi` are ignored; invalid env content silently yields `0`, potentially misclassifying caller as root.
- Trusts process environment; if env is user-controlled or stale, identity decisions may be wrong.
- No validation for negative/out-of-range values.

**Study notes**
- This is intentionally minimal and fast, suitable for early init paths.
- Any caller needing stronger safety should wrap with validation/error handling rather than relying on silent fallback behavior.

