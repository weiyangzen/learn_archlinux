# Research: sources/virtualization-containers/moby/vendor/golang.org/x/text/encoding/encoding.go

Source group: `group-034335-ba46f39f5a09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/text/encoding/encoding.go`

**Purpose**
- Defines the core `encoding` package API used by `golang.org/x/text` encodings to convert between legacy charsets and UTF-8.
- Provides shared wrappers/utilities (`Decoder`, `Encoder`, error-handling adapters, UTF-8 validator, special encodings like `Nop`/`Replacement`).

**Important symbols / behavior**
- `type Encoding interface { NewDecoder(); NewEncoder() }`: contract implemented by concrete charset packages.
- `type Decoder` / `type Encoder`: thin wrappers over `transform.Transformer` with helper methods:
  - `Bytes`, `String`, streaming wrappers `Reader` / `Writer`.
- `Nop`: pass-through encoding (`transform.Nop`), including invalid UTF-8 passthrough.
- `Replacement`: WHATWG replacement encoding behavior:
  - Decoder emits a single `U+FFFD` at EOF.
  - Encoder copies valid UTF-8 runes and substitutes invalid sequences with `U+FFFD`.
- Unsupported-rune policies for encoders:
  - `HTMLEscapeUnsupported`: emits numeric HTML escapes (`&#...;`).
  - `ReplaceUnsupported`: emits encoding-specific replacement byte (`repertoireError.Replacement()`).
- `ErrInvalidUTF8` + `UTF8Validator`: strict validator transformer for fail-fast UTF-8 checking before encoding.
- `ASCIISub` constant (`0x1A`): recommended ASCII substitute marker.

**Dependencies**
- Stdlib: `errors`, `io`, `strconv`, `unicode/utf8`.
- `golang.org/x/text/transform`: streaming transform contracts and sentinel errors (`ErrShortDst`, `ErrShortSrc`).
- Internal `identifier` package for encoding IDs (`Replacement.ID()`).

**Integration role in repo/vendor tree**
- Acts as foundational glue for all vendored `x/text/encoding/*` charset implementations.
- Enables Moby/vendor consumers to compose transcoding pipelines and stream transformations consistently.
- Error wrapper model (`errorHandler`) lets higher-level code choose compatibility behavior without changing underlying encoder implementations.

**Risks / edge cases**
- Documented TODO notes inconsistency in decoder error semantics; behavior may be surprising across encodings.
- `ReplaceUnsupported`/`HTMLEscapeUnsupported` are lossy and may create ambiguity with genuine input sequences.
- `Encoder` default behavior tolerates invalid UTF-8 by converting to `U+FFFD` unless caller chains `UTF8Validator`.
- `errorToHTML` buffer fit check is tight and easy to misuse if assumptions change.
- Streaming correctness depends on proper handling of `atEOF` and short source/destination conditions.

**Study notes**
- Understand `transform.Transformer` contract first (especially partial consumption and retry semantics).
- Trace `errorHandler.Transform` carefully: it retries underlying encoder after per-rune fallback substitution.
- Compare `Replacement` behavior to WHATWG spec expectations for browser-compat encodings.
- For strict data pipelines, pair encoders with `transform.Chain(UTF8Validator, encoder)` to avoid silent replacement.

