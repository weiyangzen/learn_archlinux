# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/text/transform/transform.go

Source group: `group-037673-7685cc78c164`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/transform/transform.go`

### Purpose
Core transformation framework for byte-stream processing in `golang.org/x/text/transform`: defines transformer contracts plus reusable adapters for `io.Reader`/`io.Writer`, chaining, and helper conversion APIs (`String`, `Bytes`, `Append`).

### Important symbols and configuration
- `Transformer` interface: `Transform(dst, src, atEOF)` + `Reset()`, with strict semantics around `nDst`, `nSrc`, and partial-progress error handling.
- `SpanningTransformer`: adds `Span(src, atEOF)` for fast “unchanged prefix” detection.
- Sentinel errors: `ErrShortDst`, `ErrShortSrc`, `ErrEndOfSpan`, plus internal guards `errInconsistentByteCount`, `errShortInternal`.
- Wrappers:
  - `Reader`: transforms while reading from upstream `io.Reader`.
  - `Writer`: transforms while writing to downstream `io.Writer`; requires `Close()` flush.
- Built-ins: `Nop` (identity, spanning), `Discard` (consume/drop all input), `RemoveFunc` (deprecated rune filter).
- Composition: `Chain(t ...Transformer)` builds multi-stage pipeline with internal link buffers.
- Helpers: `String`, `Bytes`, `Append`, internal `doAppend`, `grow`.
- Buffer constants: `defaultBufSize = 4096`, `initialBufSize = 128`.

### Dependencies
- Standard libs only: `bytes`, `errors`, `io`, `unicode/utf8`.
- No direct project-specific imports; this file is a vendor utility layer.

### Integration role
- Acts as the low-level adapter layer that lets higher-level text/encoding normalizers and charset converters plug into Go stream/file I/O uniformly.
- In vendored `skopeo`, likely supports any dependency path that needs robust incremental text transformation without loading full content.

### Risks and edge cases
- Stateful transformers: callers must respect `Reset()` semantics; helpers call `Reset` internally.
- Progress-sensitive loops: incorrect custom transformer behavior can trigger `errInconsistentByteCount` or stall paths.
- `Writer.Close()` is mandatory for lookahead/stateful transforms; skipping it can silently truncate final output.
- `Chain` can hit `errShortInternal` when internal buffers cannot progress (e.g., pathological lookahead requirements).
- Invalid UTF-8 in `RemoveFunc` is rewritten with `RuneError` bytes (`\uFFFD`) unless filtered out.

### Study notes
- Key contract to internalize: always consume returned `nDst`/`nSrc` before handling `err`.
- Understand error precedence in `Reader`: upstream read error may override/compete with transformer error.
- `String` fast-path/common-prefix logic is optimized to avoid allocations when transform is identity-like.
- `ErrShortDst`/`ErrShortSrc` are normal control flow, not necessarily fatal errors.

