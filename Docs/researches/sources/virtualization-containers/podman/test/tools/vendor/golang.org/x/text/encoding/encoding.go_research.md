# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/encoding/encoding.go

Source group: `group-035055-adea1ada6b03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/encoding/encoding.go`

**Purpose**
Defines the core abstraction layer for character-set transcoding in `golang.org/x/text/encoding`: an `Encoding` interface plus reusable `Decoder`/`Encoder` wrappers over `transform.Transformer`. It also provides standard helpers (`Nop`, `Replacement`, UTF-8 validation, unsupported-rune handlers).

**Important symbols / configuration**
- `type Encoding`: requires `NewDecoder()` and `NewEncoder()`.
- `type Decoder` / `type Encoder`: thin wrappers exposing `Bytes`, `String`, `Reader`/`Writer`.
- `var Nop Encoding`: pass-through transform, no UTF-8 repair.
- `var Replacement Encoding`: WHATWG replacement behavior.
- `replacementDecoder` / `replacementEncoder`: concrete transform logic for replacement codec.
- `HTMLEscapeUnsupported`, `ReplaceUnsupported`: wrap encoders with fallback behavior for repertoire errors.
- `type errorHandler`: intercepts `repertoireError` and injects fallback bytes.
- `ErrInvalidUTF8`, `UTF8Validator`: explicit UTF-8 validation transformer.
- `ASCIISub`: ASCII substitute (`0x1A`) constant for text-comparison guidance.

**Dependencies**
- Stdlib: `errors`, `io`, `strconv`, `unicode/utf8`.
- External: `golang.org/x/text/transform`.
- Internal package: `golang.org/x/text/encoding/internal/identifier` (used by `replacement.ID()`).

**Integration role**
This is the shared contract and utility layer used by concrete encoding packages (e.g., charmap/japanese). In this vendored Podman test-tools tree, it enables deterministic text transcoding behavior in tooling that depends on x/text, including error/short-buffer semantics aligned with `transform`.

**Risks / edge cases**
- Decoder behavior intentionally replaces undecodable bytes with `U+FFFD`; callers expecting hard errors may be surprised.
- Encoder behavior differs: unsupported runes surface errors unless wrapped (`HTMLEscapeUnsupported` / `ReplaceUnsupported`), which can introduce lossy output.
- HTML escape fallback is ambiguous with legitimate input sequences and may cause irreversible data loss.
- `UTF8Validator` must be explicitly chained; otherwise invalid UTF-8 may be normalized/replaced instead of rejected.
- Buffer-boundary handling (`ErrShortDst`, `ErrShortSrc`) is central; misuse in streaming contexts can cause partial-transform bugs.

**Study notes**
- Read this with `transform.Transformer` contract in mind (`Transform`, `Reset`, short src/dst signaling).
- Focus on how `errorHandler.Transform` resumes after repertoire errors; this is the key extension point.
- Contrast `Nop` vs `Replacement` to understand strictness spectrum.
- TODO comments at top indicate known consistency/documentation tension around decoder error behavior and normalization assumptions.

