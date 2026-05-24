# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/parsers/parsers.go

Source group: `group-028045-e81190a5752d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/parsers/parsers.go`

**Purpose**
- Small utility parser package for normalized string parsing used by storage/container code paths.
- Implements:
  - `key=value` option parsing.
  - cgroup-style unsigned integer list/range parsing (e.g., CPU/mem set syntax).

**Important symbols / behavior**
- `ParseKeyValueOpt(opt string) (string, string, error)`
  - Uses `strings.Cut(opt, "=")`.
  - Returns trimmed key/value (`strings.TrimSpace`).
  - Errors only when `=` is missing.
  - Does **not** reject empty key or empty value.
- `ParseUintList(val string) (map[int]bool, error)`
  - Empty input returns empty map, no error.
  - Supports single ints and ranges split by `,` and `-`.
  - Range validation: rejects `max < min`.
  - Uses map-as-set (`map[int]bool`) to deduplicate and normalize ordering.
  - Leading-zero numbers are accepted because parsing uses `strconv.Atoi`.

**Dependencies**
- Standard library only: `fmt`, `strconv`, `strings`.
- Uses `strings.SplitSeq`, tying behavior/toolchain compatibility to newer Go `strings` iterator APIs.

**Integration role**
- Low-level parsing primitive likely reused by higher-level config/cgroup option handling.
- Converts textual kernel/cgroup-like input into canonical in-memory set form for downstream scheduling/resource logic.

**Risks / edge cases**
- Error granularity is coarse in `ParseUintList` (`invalid format: <whole input>`), which can reduce debuggability.
- `ParseUintList` accepts negative integers (`Atoi`), despite “Uint” naming; caller must enforce non-negative semantics if required.
- `ParseKeyValueOpt` allows empty key/value; may permit malformed options unless caller validates.
- Large ranges (`0-100000000`) can cause heavy CPU/memory expansion.

**Study notes**
- If tracing bugs, first confirm caller-level validation assumptions (non-empty key/value, non-negative IDs, bounded ranges).
- Check call sites for reliance on deterministic order; map output is intentionally unordered.
- If portability issues appear, verify Go version support for `strings.SplitSeq`.

