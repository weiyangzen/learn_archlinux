# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/dump/dump.go

Source group: `group-037564-4c5ec39c4f10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/dump/dump.go`

**Purpose**
- Implements Unix-only serialization of a `minimal.TOC` into the `composefs-info dump` textual format.
- Emits one normalized filesystem node per line, including metadata, payload path/link target, verity digest, and xattrs.

**Important symbols / configuration**
- Escape flags:
  - `ESCAPE_STANDARD`, `NOESCAPE_SPACE`, `ESCAPE_EQUAL`, `ESCAPE_LONE_DASH`
  - Used by `escaped` / `escapedOptional` to preserve format-safe output (`-`, whitespace/control chars, `=`).
- `getStMode(mode, typ)`:
  - Maps `minimal.Type*` to `unix.S_IF*` bits; errors on unknown type.
- `dumpNode(...)`:
  - Recursively ensures parent directories exist in output.
  - Deduplicates by cleaned absolute path via `added` map and `reflect.DeepEqual`.
  - Computes link count from `links` map, emits stat-like fields, payload, inline placeholder (`-`), verity digest, then xattrs.
- `GenerateDump(tocI, verityDigests)`:
  - Type-checks `*minimal.TOC`, streams output through `io.Pipe` from a goroutine.
  - Precomputes hardlink reference counts (excluding symlinks).
  - Emits synthetic root when TOC is empty.
  - Skips `minimal.TypeChunk` entries.

**Dependencies**
- `go.podman.io/storage/pkg/chunked/internal/minimal` for TOC schema/types.
- `.../internal/path` (`CleanAbsPath`, `RegularFilePathForValidatedDigest`) for path canonicalization and content-addressed file mapping.
- `github.com/opencontainers/go-digest` for digest validation/parsing.
- `golang.org/x/sys/unix` for mode/type constants and `Mkdev`.

**Integration role**
- Acts as a formatting bridge between internal chunked-image metadata (`minimal.TOC`) and composefs-compatible dump consumers.
- Verity digests are injected externally through `verityDigests map[string]string`, keyed by resolved payload path.

**Risks / edge cases**
- Xattr output order is nondeterministic (`for k := range map`), so dump text may vary across runs.
- `GenerateDump` passes `&e` from a range loop into `dumpNode`; behavior is Go-version-sensitive (safe in newer per-iteration semantics, risky in older semantics).
- Link count heuristic (`links[entry.Name] + links[entry.Linkname] + 1`) may be hard to reason about for unusual link graphs.
- Missing `ModTime` defaults to Unix epoch (`0`), which may surprise downstream comparisons.
- Any invalid base64 xattr value or malformed digest aborts stream generation via `CloseWithError`.

**Study notes**
- This code is format-emission focused, not TOC construction or validation.
- Path normalization (`CleanAbsPath`) is central to dedup and parent synthesis correctness.
- To verify behavior, test with:
  - hardlinks vs symlinks,
  - xattrs containing control bytes and `=`,
  - empty TOC,
  - entries with digest-only payloads,
  - repeated paths with mismatched metadata (should error).

