# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/armor/encode.go

Source group: `group-032940-4ae8e73d555a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/armor/armor.go`

**Purpose**
Implements streaming decode of OpenPGP ASCII armor blocks (RFC 4880-style), including preamble/header parsing and base64 body decoding.

**Important symbols/configuration**
- `type Block`: decoded container with `Type`, `Header`, and streaming `Body`.
- `ArmorCorrupt`: structural parse error (`errors.StructuralError("armor invalid")`).
- `lineReader`: reads armor body line-by-line, stops on `-----END ...` or checksum line (`=xxxx`), enforces max line length `96`.
- `openpgpReader`: thin wrapper over base64 decoder.
- `Decode(in io.Reader)`: scans past leading garbage, finds `-----BEGIN ...-----`, parses headers, wires `Body` as `base64.NewDecoder(...)`.

**Dependencies**
- Stdlib: `bufio`, `bytes`, `encoding/base64`, `io`.
- External: `github.com/ProtonMail/go-crypto/openpgp/errors`.

**Integration role**
Decode entrypoint used by OpenPGP consumers to stream armored payloads into binary packets without buffering whole content; tolerant of noisy input before a valid armor block.

**Risks / behavior caveats**
- CRC checksum is explicitly ignored on decode (accepts checksum line but does not validate).
- `Decode` may read beyond current block; caller cannot safely reuse the same reader for strict boundary-sensitive protocols.
- Header continuation logic appends raw continuation bytes; malformed header formatting may cause fallback to scanning next block.
- Hard line-length validation (`>96`) rejects nonconforming emitters.

**Study notes**
- `goto TryNextBlock` is intentional resync behavior after malformed headers.
- Read-line `isPrefix` handling is defensive against oversized lines during scan/header parsing.
- Body EOF is synthetic at armor end/checksum, not underlying stream EOF.

---

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/armor/encode.go`

**Purpose**
Implements streaming encode of binary data into OpenPGP ASCII armor, including headers, base64 line wrapping, optional CRC24 footer, and trailer.

**Important symbols/configuration**
- `crc24Init`, `crc24Poly`, `crc24(...)`: RFC 4880 CRC24 implementation.
- `lineBreaker`: wraps base64 output at fixed line length (`64` chars).
- `encoding` (`io.WriteCloser`): write path stack is `encoding -> base64 encoder -> lineBreaker -> out`; tracks running CRC when enabled.
- `encode(...)`: shared constructor; writes `BEGIN`, sorted headers, blank line, and returns `encoding`.
- `Encode(...)`: default with checksum enabled.
- `EncodeWithChecksumOption(...)`: caller-controlled checksum emission; matches modern guidance that CRC footer is optional.

**Dependencies**
- Stdlib: `encoding/base64`, `io`, `sort`.
- No external package dependency in this file.

**Integration role**
Primary armor output path for OpenPGP material (keys, signatures, messages) in Moby’s vendored crypto stack; deterministic header order helps reproducible output.

**Risks / behavior caveats**
- Caller must `Close()` returned writer; otherwise final base64 flush, optional checksum, and `END` trailer are missing.
- `lineBreaker.Write` uses recursion for overflow handling; safe in practice for normal chunk sizes but non-iterative design is less straightforward.
- Newline style is fixed to `\n` (not CRLF), which may matter for strict cross-platform text expectations.
- `breaker.Close()` error is ignored in `encoding.Close()` (called without checking return), potentially masking final write failures.

**Study notes**
- Deterministic header serialization via `sort.Strings(keys)` is useful for stable tests/diffs.
- Optional checksum toggle reflects interoperability tradeoff with legacy implementations.

