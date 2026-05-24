# Research: sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/internal/snapref/decode_other.go

Source group: `group-037327-1f4c1e00cf82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/internal/snapref/LICENSE`
- **Purpose:** Defines redistribution terms for vendored Snappy-Go code.
- **Important symbols/configuration:** BSD-3-Clause style conditions, including source/binary notice retention and Google/contributor non-endorsement clause.
- **Dependencies:** None (legal text).
- **Integration role:** Governs how this vendored `snapref` implementation can be redistributed inside `klauspost/compress` and downstream projects (e.g., `skopeo` builds).
- **Risks:** License compliance risk if notices are stripped from source or binary distributions.
- **Study notes:** Treat as permissive license with attribution requirements and warranty disclaimer.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/internal/snapref/decode.go`
- **Purpose:** Public decode entrypoints for Snappy block format plus streaming `Reader` for Snappy framing format.
- **Important symbols/configuration:** `ErrCorrupt`, `ErrTooLarge`, `ErrUnsupported`; `DecodedLen`/`decodedLen`; `Decode`; `Reader` state (`decoded`, `buf`, `i/j`, `readHeader`); `fill()` chunk-state machine; checksum validation via `crc`.
- **Dependencies:** `encoding/binary`, `errors`, `io`, and package-level constants/helpers from `snappy.go` and `decode_other.go`.
- **Integration role:** Converts compressed chunks into plaintext for both one-shot block decode and streaming reads, enforcing framing rules and checksums.
- **Risks:** Strict corruption checks can reject malformed/partial streams early; memory use is fixed around max block sizes; assumes non-overlapping `dst/src` in `Decode`.
- **Study notes:** `fill()` is the key control flow: stream header first, then per-chunk decode/skip/unskippable handling, with CRC gate before exposing bytes.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/internal/snapref/decode_other.go`
- **Purpose:** Pure-Go core Snappy block decoder (`decode`) used by `Decode`.
- **Important symbols/configuration:** Tag handling (`tagLiteral`, `tagCopy1/2/4`), error codes (`decodeErrCodeCorrupt`, `decodeErrCodeUnsupportedLiteralLength`), overlap-safe forward copy path.
- **Dependencies:** Package constants from `snappy.go`; invoked by `decode.go`.
- **Integration role:** Performs byte-level interpretation of Snappy tokens after header length is parsed.
- **Risks:** Boundary arithmetic is subtle; correctness depends on offset/length checks and final `d == len(dst)` invariant.
- **Study notes:** Literal-length extension cases (`x == 60..63`) and overlap copy behavior are the critical correctness areas.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/internal/snapref/encode.go`
- **Purpose:** Public Snappy block encoder and framing `Writer` implementation.
- **Important symbols/configuration:** `Encode`, `MaxEncodedLen`, `NewWriter` (deprecated path), `NewBufferedWriter`, `Writer` (`ibuf`, `obuf`, `wroteStreamHeader`), `write`, `Flush`, `Close`, `errClosed`; compression bypass threshold (~12.5% improvement required).
- **Dependencies:** `encoding/binary`, `errors`, `io`, plus package constants/helpers and `encodeBlock` from `encode_other.go`.
- **Integration role:** Produces interoperable Snappy block/framing output with checksummed chunks and optional buffering.
- **Risks:** `Writer` is not documented as concurrency-safe; deprecated unbuffered writer performs poorly for many small writes; `Close` marks writer closed via sticky `errClosed`.
- **Study notes:** Stream write path chooses compressed vs uncompressed per chunk; chunk header/checksum layout mirrors framing spec.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/internal/snapref/encode_other.go`
- **Purpose:** Pure-Go core encoder primitives and main match-finding compressor loop.
- **Important symbols/configuration:** `load32/load64`, `emitLiteral`, `emitCopy`, `hash`, `EncodeBlockInto`, `encodeBlock`; hash table up to `1<<14`; `inputMargin`-aware scanning and heuristic skip growth.
- **Dependencies:** Package constants (`maxBlockSize`, tags, `minNonLiteralBlockSize`) and `MaxEncodedLen`.
- **Integration role:** Implements actual compression decisions and token emission used by `Encode`/`Writer`.
- **Risks:** Performance/correctness sensitive to low-level bounds assumptions; heuristics trade compression ratio for speed; relies on max block-size constraints.
- **Study notes:** Focus on match-skip heuristic and copy emission splitting logic (`64±4` behavior), as these drive speed/ratio characteristics.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/internal/snapref/snappy.go`
- **Purpose:** Package-level format documentation and shared constants/checksum implementation.
- **Important symbols/configuration:** Tag constants (`tagLiteral`, `tagCopy1/2/4`), framing constants (`chunkType*`, `magicChunk`, `maxBlockSize`, `obufLen`), CRC table and `crc()` masking/rotation rule.
- **Dependencies:** `hash/crc32`.
- **Integration role:** Central contract for both encoder and decoder: wire tags, chunk sizing, framing identifiers, and checksum algorithm.
- **Risks:** Any change to constants or checksum transform breaks compatibility with Snappy framing/block consumers.
- **Study notes:** This file is the spec anchor for the rest of `snapref`; read it first to interpret encode/decode behavior correctly.

