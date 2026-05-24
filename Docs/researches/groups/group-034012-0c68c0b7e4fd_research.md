## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/leb128/leb128.go`

**Purpose**
Implements LEB128 encode/decode helpers for signed/unsigned 32-bit and 64-bit integers, plus a WebAssembly-specific signed 33-bit decode path (`DecodeInt33AsInt64`) used for block type/index encoding constraints.

**Important symbols / configuration**
- Constants:
  - `maxVarintLen32=5`, `maxVarintLen33=5`, `maxVarintLen64=10`: byte-length caps for overflow checks.
  - `int33Mask*`, `int64Mask*`: bit masks for sign handling and range normalization.
- Errors:
  - `errOverflow32`, `errOverflow33`, `errOverflow64`: explicit overflow signals.
- Encoders:
  - `EncodeInt32/EncodeInt64`: signed LEB128 with sign-bit-aware continuation logic.
  - `EncodeUint32/EncodeUint64`: unsigned LEB128 loop until remaining value is zero.
- Decoders:
  - Stream-based: `DecodeUint32`, `DecodeInt32`, `DecodeInt33AsInt64`, `DecodeInt64` (`io.ByteReader`).
  - Buffer-based: `LoadUint32`, `LoadUint64`, `LoadInt32`, `LoadInt64`.
  - Internal shared helpers: `decodeUint32`, `decodeInt32`, `decodeInt64` via `nextByte` callback abstraction.

**Dependencies**
- Standard library only: `errors`, `fmt`, `io`.
- Algorithm notes reference Go’s `encoding/binary/varint.go` behavior for unsigned decoding logic and overflow policy.

**Integration role**
- Core low-level binary codec utility in vendored `wazero` internals.
- Supports parsing and emitting varints in Wasm-related binary paths where strict size/sign correctness matters.
- `DecodeInt33AsInt64` is a protocol-specific bridge: encoded as signed LEB128 but constrained to Wasm’s 33-bit interpretation rules.

**Risks / edge cases**
- Multiple manual overflow/sign-extension branches are marked `fixme: can be optimized`; complexity increases maintenance and regression risk.
- Error semantics differ slightly by API:
  - `Load*` may return raw `io.EOF`.
  - `decodeInt*` wraps read failures as `fmt.Errorf("readByte failed: %w", err)`.
- Signed overflow validation depends on “unused high bits” checks in final byte; subtle changes could break spec compliance.
- Int33 path has custom masking/translation logic (`2^33` wrap/subtract) that is easy to misread or alter incorrectly.

**Study notes**
- Read in order: `EncodeInt64` and `EncodeUint64` first (clear base behavior), then `decodeUint32`, then signed decoders.
- Focus on three concepts:
  1. Continuation bit (`0x80`) loop termination.
  2. Sign extension trigger (`0x40`) in signed decoders.
  3. Final-byte unused-bit overflow validation at max varint length.
- Compare `decodeUint32` vs `LoadUint64` to see how 32-bit and 64-bit overflow guards differ.
