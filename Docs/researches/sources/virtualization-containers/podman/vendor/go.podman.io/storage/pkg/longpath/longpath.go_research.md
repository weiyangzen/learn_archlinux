# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/longpath/longpath.go

Source group: `group-035771-30d8343b842c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/longpath/longpath.go`

**Purpose**
- Provides a minimal Windows-specific helper for normalizing filesystem paths into Windows “long path” form (`\\?\...`), including UNC handling.

**Important symbols / configuration**
- `const Prefix = "\\\\?\\"`
  - Canonical long-path prefix used by Windows APIs.
- `func AddPrefix(path string) string`
  - Idempotently adds `Prefix` if absent.
  - Special-cases UNC input (`\\server\share\...`): rewrites to `\\?\UNC\server\share\...` via `Prefix + "UNC" + path[1:]`.
  - Non-UNC input becomes `\\?\` + original path.

**Dependencies**
- Standard library only: `strings` (`HasPrefix` checks).
- No external config, no OS calls; pure string transformation.

**Integration role**
- Utility layer used by storage/path handling code to prepare Windows paths before file operations.
- Being under `vendor/go.podman.io/storage/...` suggests it is consumed transitively by Podman storage internals on Windows builds.

**Risks / edge cases**
- Pure prefix logic; does not validate path correctness, normalization, or legality.
- Uses case-sensitive prefix check; Windows paths are case-insensitive, but the literal prefix is expected in this exact form.
- Relative paths are still prefixed (e.g., `foo\bar` -> `\\?\foo\bar`), which may be invalid for some Windows API expectations.
- Mixed/odd inputs (already malformed UNC, forward slashes, trailing spaces/dots) are not sanitized.

**Study notes**
- This file is intentionally narrow in scope: “add prefix safely, including UNC conversion.”
- Key behavior to remember: UNC needs `\\?\UNC\...`, not just `\\?\` + original `\\...`.
- Good candidate to pair with call-site review: check whether callers ensure absolute paths before invoking `AddPrefix`.

