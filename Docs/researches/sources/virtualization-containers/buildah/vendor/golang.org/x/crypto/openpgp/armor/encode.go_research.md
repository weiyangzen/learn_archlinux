# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/openpgp/armor/encode.go

Source group: `group-028073-5bcc1fc0d767`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/openpgp/armor/armor.go`

- **Purpose**: Implements streaming decode of OpenPGP ASCII Armor blocks (`-----BEGIN ...-----`), including base64 body decode and RFC 4880 CRC24 checksum verification.
- **Important symbols/configuration**:
  - `Block`: decoded unit with `Type`, `Header`, and streaming `Body`.
  - `Decode(in io.Reader)`: scans past leading garbage, parses armor preamble + headers, then exposes decoded body reader.
  - `crc24`, `crc24Init`, `crc24Poly`, `crc24Mask`: checksum implementation/constants.
  - `lineReader`: reads line-oriented armored payload, detects checksum line (`=xxxx`) and end marker.
  - `openpgpReader`: wraps base64 decoder and validates running CRC at EOF.
  - `ArmorCorrupt`: structural parse/validation error (`errors.StructuralError`).
- **Dependencies**:
  - Stdlib: `bufio`, `bytes`, `encoding/base64`, `io`.
  - External: `golang.org/x/crypto/openpgp/errors`.
- **Integration role**:
  - Entry point for consuming armored OpenPGP material in vendored `x/crypto/openpgp`.
  - Produces a streaming `io.Reader` so large armored inputs are processed without full buffering.
  - Paired with `encode.go` for round-trip armor encode/decode behavior.
- **Risks / edge behavior**:
  - Package-level risk: upstream marks OpenPGP package deprecated/unmaintained except security fixes.
  - `Decode` may read past block end; caller cannot safely reuse the original input reader afterward (explicitly documented).
  - Header parsing is strict (`": "` delimiter required); malformed header triggers skip to next block.
  - Line length >96 bytes in payload is treated as corruption.
  - If checksum line is absent, decode can still complete (`crcSet` gates validation), so integrity check is conditional.
- **Study notes**:
  - Control flow label `TryNextBlock` is central to recovery from malformed candidate blocks.
  - `ReadLine` continuation handling (`isPrefix`) is used both for skipping oversized lines and for folded header values.
  - CRC verification is deferred to EOF in `openpgpReader.Read`, not during line parsing.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/openpgp/armor/encode.go`

- **Purpose**: Implements streaming OpenPGP ASCII Armor encoding: emits preamble/headers, base64 body with fixed-width lines, CRC24 trailer, and end marker.
- **Important symbols/configuration**:
  - `Encode(out, blockType, headers)`: factory returning `io.WriteCloser` for armored output.
  - `encoding`: writer stack owner; updates CRC in `Write`, finalizes checksum/trailer in `Close`.
  - `lineBreaker` with length `64`: wraps base64 output into 64-byte lines separated by `\n`.
  - `writeSlices`: helper for ordered multi-slice writes.
  - Constants/vars: `armorHeaderSep`, `blockEnd` (`\n=`), `armorEndOfLineOut` (`-----\n`).
- **Dependencies**:
  - Stdlib: `encoding/base64`, `io`.
  - Shares CRC logic/constants and armor marker bytes from `armor.go` (same package).
- **Integration role**:
  - Write-side complement of decoder for creating interoperable armored blobs (signatures, keys, encrypted packets).
  - Designed for streaming pipelines (does not require full plaintext in memory).
- **Risks / edge behavior**:
  - Callers must invoke `Close()` to flush base64 encoder, append checksum, and write armor trailer; otherwise output is incomplete.
  - Header iteration over `map[string]string` is nondeterministic order in Go; output header order may vary between runs.
  - `lineBreaker.Close()` error is ignored in `encoding.Close()` (`e.breaker.Close()` return value not checked), which can hide write failures.
- **Study notes**:
  - Writer layering is explicit and useful for debugging: `encoding -> base64 encoder -> lineBreaker -> out`.
  - CRC is computed over raw input bytes before base64 transform, matching OpenPGP armor requirements.
  - Output format choices (64-char lines, LF newlines) are hardcoded rather than configurable.

