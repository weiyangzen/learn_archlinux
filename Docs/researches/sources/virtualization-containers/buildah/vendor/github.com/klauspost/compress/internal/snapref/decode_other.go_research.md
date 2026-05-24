# Research: sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/internal/snapref/decode_other.go

Source group: `group-027723-27d4bc1c2f6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/internal/snapref/LICENSE`
- **Purpose:** BSD-3-Clause-style license text for `snapref` (Snappy-Go derived code).
- **Important terms/configuration:** Redistribution allowed in source/binary with notice retention; no endorsement using Google/contributor names; warranty/liability disclaimer.
- **Dependencies:** None (legal metadata file).
- **Integration role:** Governs reuse/compliance of this vendored compression implementation inside Buildah’s dependency tree.
- **Risks:** Packaging/compliance risk if notices are dropped from redistributed binaries/docs.
- **Study notes:** Treat as third-party license artifact; ensure license scanners map it correctly.

## `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/internal/snapref/decode.go`
- **Purpose:** High-level Snappy decoding for block format (`Decode`, `DecodedLen`) plus stream/framing reader (`Reader`, `NewReader`, `Read`, `ReadByte`).
- **Important symbols/configuration:** `ErrCorrupt`, `ErrTooLarge`, `ErrUnsupported`; `decodedLen` varint header parsing; `fill()` framing chunk parser; checksum enforcement via `crc`.
- **Dependencies:** `encoding/binary`, `errors`, `io`; package constants/functions from `snappy.go` and low-level `decode()` from `decode_other.go`.
- **Integration role:** Entry point when consumers need Snappy decompression from raw blocks or framed streams.
- **Risks:** Strict framing checks can reject malformed/partial input as `ErrCorrupt`; `chunkLen > len(buf)` yields `ErrUnsupported`; relies on non-overlap contract for `Decode(dst, src)`.
- **Study notes:** Separate mental models for block vs stream format; `Reader.fill` is the core state machine.

## `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/internal/snapref/decode_other.go`
- **Purpose:** Core block decompression engine (`decode`) that interprets literal/copy tags and reconstructs output bytes.
- **Important symbols/configuration:** Tag handling (`tagLiteral`, `tagCopy1/2/4`), error return codes (`decodeErrCodeCorrupt`, `decodeErrCodeUnsupportedLiteralLength`), overlap-safe forward copy logic.
- **Dependencies:** Uses constants defined in `snappy.go`; called by `Decode` in `decode.go`.
- **Integration role:** Performance-critical decoder primitive under public API.
- **Risks:** Highly index-sensitive logic; any bounds/offset bug would corrupt output or trigger false corruption; relies on caller-provided exact decoded length.
- **Study notes:** Pay attention to length encoding variants (`x<60`, `x==60..63`) and copy semantics for overlapping back-references.

## `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/internal/snapref/encode.go`
- **Purpose:** High-level Snappy encoding for block format (`Encode`, `MaxEncodedLen`) and framing writer (`Writer`, `NewWriter`, `NewBufferedWriter`, `Write`, `Flush`, `Close`).
- **Important symbols/configuration:** `inputMargin`, `minNonLiteralBlockSize`, `errClosed`; framing chunk decision uses compression threshold (must beat uncompressed by 12.5%).
- **Dependencies:** `encoding/binary`, `errors`, `io`; low-level `encodeBlock`/emit helpers from `encode_other.go`; constants/crc from `snappy.go`.
- **Integration role:** Produces Snappy-compatible compressed data for both one-shot blocks and streaming writers.
- **Risks:** Deprecated `NewWriter` path performs poorly for many small writes; caller must `Close` buffered writer to flush final data; `MaxEncodedLen` guards 32-bit format limit.
- **Study notes:** Distinguish unbuffered compatibility mode vs buffered framing mode; writer tracks sticky error state (`w.err`).

## `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/internal/snapref/encode_other.go`
- **Purpose:** Low-level encoder internals: literal/copy emission, hash-table match finding, and block compressor (`encodeBlock`), plus `EncodeBlockInto`.
- **Important symbols/configuration:** `emitLiteral`, `emitCopy`, `hash`, `load32/load64`; adaptive skip heuristic; table size up to `1<<14`; block-size split logic in `EncodeBlockInto`.
- **Dependencies:** Package constants (`maxBlockSize`, tag constants) from `snappy.go`; invoked by `encode.go`.
- **Integration role:** Main compression hot path affecting speed and ratio.
- **Risks:** Algorithmic complexity and manual bounds assumptions make this fragile to modifications; heuristic changes can alter compression ratio/perf tradeoffs.
- **Study notes:** Core behavior mirrors canonical Snappy strategy; key idea is hash-based 4-byte match detection then match extension.

## `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/internal/snapref/snappy.go`
- **Purpose:** Package-level Snappy format documentation and shared constants/utilities (tags, framing constants, checksum).
- **Important symbols/configuration:** `tagLiteral/tagCopy1/tagCopy2/tagCopy4`; framing constants (`magicChunk`, chunk types); limits (`maxBlockSize=65536`, `maxEncodedLenOfMaxBlockSize=76490`); `crc` with Castagnoli polynomial and Snappy masking.
- **Dependencies:** `hash/crc32`.
- **Integration role:** Single source for wire-format constants used across encode/decode implementations.
- **Risks:** Constant drift would break compatibility; checksum implementation must match framing spec exactly.
- **Study notes:** This file is the format “contract”; read first before changing encoder/decoder behavior.

