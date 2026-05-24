# Research: sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/encoding.go

Source group: `group-035879-91f92e57539f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/encoding.go`

**Purpose**
- Defines the core abstraction for text encodings in `golang.org/x/text/encoding`: `Encoding`, `Decoder`, `Encoder`, and helper transformers.
- Provides reusable wrappers/utilities for conversion between legacy encodings and UTF-8, including fallback/error-handling behavior.

**Important symbols / configuration**
- `type Encoding interface`: requires `NewDecoder()` and `NewEncoder()`.
- `type Decoder` / `type Encoder`: thin wrappers over `transform.Transformer` with convenience methods:
  - `Bytes`, `String`, stream adapters `Reader`/`Writer`.
- `var Nop Encoding`: passthrough encoding (`transform.Nop`), preserves bytes as-is.
- `var Replacement Encoding`: WHATWG replacement behavior.
  - `replacementDecoder`: emits exactly one `U+FFFD` at EOF.
  - `replacementEncoder`: validates/decodes UTF-8 input and replaces invalid sequences with `U+FFFD`.
- Unsupported-rune handling wrappers:
  - `HTMLEscapeUnsupported(e *Encoder)` -> uses numeric HTML escapes (`&#...;`).
  - `ReplaceUnsupported(e *Encoder)` -> uses encoding-specific replacement byte via `repertoireError.Replacement()`.
  - Implemented through `errorHandler` that intercepts repertoire errors and resumes transform.
- UTF-8 validation:
  - `ErrInvalidUTF8`
  - `UTF8Validator` transformer: fails on first invalid UTF-8 rune (or `ErrShortSrc` for incomplete multibyte input).

**Dependencies**
- Stdlib: `errors`, `io`, `strconv`, `unicode/utf8`.
- x/text internals:
  - `golang.org/x/text/transform` for streaming transformer contracts and sentinel errors.
  - `golang.org/x/text/encoding/internal/identifier` for replacement encoding MIB metadata.

**Integration role**
- Foundational vendored layer used by concrete encoding packages (e.g., charmap/japanese) and any Podman codepaths that transcode text through x/text.
- Supplies consistent transformer composition points (`transform.NewReader/Writer`, `transform.Chain` with `UTF8Validator`).

**Risks / edge cases**
- Behavior is intentionally permissive in places (decoder replaces invalid bytes rather than erroring), which can hide data-quality issues.
- `HTMLEscapeUnsupported` may cause semantic ambiguity/data loss because escapes are indistinguishable from literal input text.
- `ReplaceUnsupported` is compatibility-focused and discouraged; replacement bytes are lossy.
- Stateful transformer usage constraint: same `Encoder`/`Decoder` should not be reused concurrently while wrapped reader/writer is active.
- TODO comments indicate known inconsistency in decode error semantics and NFC assumptions for encoders.

**Study notes**
- Error model centers on `transform` contract (`ErrShortDst`, `ErrShortSrc`) plus optional repertoire errors.
- `UTF8Validator` is the strictness toggle for pipelines that must fail-fast on malformed UTF-8 before encoding.
- `errorHandler.Transform` pattern is key: consume successful prefix, patch unsupported rune, then continue underlying transform from updated offsets.

