# Research: sources/base-system/cryptsetup/tests/tcrypt-images.tar.xz

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/cryptsetup/tests/tcrypt-images.tar.xz`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/cryptsetup/tests/tcrypt-images.tar.xz/chunk-71f4bddbd67d-00001-of-00002_research.md` |
| 2 | 262144-351900 | `Docs/researches/chunks/sources/base-system/cryptsetup/tests/tcrypt-images.tar.xz/chunk-71f4bddbd67d-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-71f4bddbd67d-00001-of-00002`

# Chunk Research: `sources/base-system/cryptsetup/tests/tcrypt-images.tar.xz` (chunk-71f4bddbd67d-00001-of-00002)

## Scope
- Source file: `sources/base-system/cryptsetup/tests/tcrypt-images.tar.xz`
- File size: `351900` bytes
- Reviewed byte range: `0-262143` (`262144` bytes)
- Method: inspected raw bytes, then decompressed **only this chunk** with a streaming XZ decompressor to analyze visible TAR payload prefix.

## Visible format and structure in this chunk
- Bytes `0..5` contain XZ magic: `fd 37 7a 58 5a 00` (`.xz` stream).
- XZ stream flags observed: `00 04`.
- Header CRC32 bytes: `e6 d6 b4 46`.
- Chunk entropy is high (`~7.996 bits/byte`), consistent with compressed binary data.
- No plaintext APIs/config tokens are visible directly in compressed bytes.

### Decompression result from this chunk alone
- Decompressing only bytes `0..262143` yields `118,109,928` bytes of TAR stream output before input ends.
- Stream is incomplete at this boundary (`eof=False`), so XZ footer/index are not in this chunk.

## Visible data inventory (from decompressed TAR prefix)

### TAR validity and metadata
- Parsed `68` TAR entries from the decompressed prefix.
- TAR header checksums matched for all parsed entries.
- TAR format signature in headers: `ustar ` with version ` \0`.
- Entry types seen:
  - `5` directory: `1`
  - `0` regular file: `67`
- Common ownership/metadata (first sampled entries):
  - `uid=1000`, `gid=1000`, `uname=milan`, `gname=milan`
  - `mtime=1325372400` (Unix timestamp)
  - Directory mode `0755`, file mode `0664`

### Top-level payload theme
All observed entries are under `tcrypt-images/` and appear to be test fixtures for TrueCrypt/VeraCrypt-compatible container/system images.

Representative examples visible in this chunk-derived TAR prefix:
- `tcrypt-images/tc_1-sha1-cbc-aes`
- `tcrypt-images/tc_1-sha1-cbc-des3_ede`
- `tcrypt-images/tc_2-ripemd160-lrw-aes-hidden`
- `tcrypt-images/tc_5-sha512-xts-aes-twofish-serpent`
- `tcrypt-images/vc_1-sha512-xts-aes`
- `tcrypt-images/vc_1-sha512-xts-camellia-serpent-kuznyechik`
- `tcrypt-images/vck_1_pw72-blake2s-xts-aes`
- `tcrypt-images/vck_1_nopw-sha512-xts-aes`
- `tcrypt-images/vcpim_1-sha256-xts-aes`
- `tcrypt-images/sys_vc_1_mbr_full-sha256-xts-aes`
- `tcrypt-images/sys_vc_1_gpt_part-sha512-xts-aes`
- `tcrypt-images/README`

### Parsed category counts (from names seen in this chunk output)
- `tc_*`: `47`
- `vc_*`: `9`
- `vck_*`: `5`
- `sys_vc_*`: `3`
- other prefixed test variants (`tck_*`, `vcpim_*`, `README`): `3`
- root directory entry: `1`

### Size distribution seen in parsed entries
- `19456`: 23 files
- `40960`: 5 files
- `281600`: 6 files
- `299008`: 25 files
- `312320`: 2 files
- `348160`: 2 files
- `18874368`: 2 files
- `69206016`: 1 file
- `130`: 1 file (`README`)
- `0`: 1 directory

### Embedded documentation visible
` tcrypt-images/README ` content recovered from this chunk-derived TAR output:
- Indicates these are TCRYPT compatibility images.
- Warns fixtures are not real images; blocks were wiped to improve compression for tests.

## Inferred control flow (consumer-side, based on data layout)
No executable control flow exists in this binary chunk itself. Likely test harness flow using this archive is:
1. Decompress XZ stream.
2. Extract TAR entries under `tcrypt-images/`.
3. Iterate image fixtures whose names encode parameters (format family, KDF/hash, mode, cipher chain, hidden/system variants).
4. Run cryptsetup/tcrypt compatibility tests against these fixture files.

## Dependencies and coupling inferred from this chunk
- Runtime/tooling dependency on XZ decompression and TAR extraction support.
- Semantic dependency on cryptsetup test scripts that interpret filename-encoded parameters (`tc_`, `vc_`, `vck_`, `sys_vc_`, hidden/system variants).
- Fixture set covers cipher/hash/mode combinations including: `aes`, `serpent`, `twofish`, `camellia`, `kuznyechik`, `blowfish`, `cast5`, `des3_ede`; modes `cbc/lrw/xts`; hashes/KDF tokens `sha1`, `sha256`, `sha512`, `ripemd160`, `blake2s`, `whirlpool`.

## Risks observed in this chunk
- Archive is a binary fixture bundle; corruption is hard to detect without full-stream integrity checks.
- Because the stream is incomplete in this chunk, footer/index/CRC validation cannot be completed here.
- Very large decompressed payload density from a small compressed prefix suggests high expansion ratio; mishandling in tooling may cause resource pressure.
- Filename-driven test semantics can silently drift if harness assumptions differ from naming conventions.

## Unresolved cross-chunk references
These require chunk `...00002-of-00002`:
- XZ stream completion (`eof` not reached in this chunk).
- XZ index/footer visibility and end-to-end integrity confirmation.
- Full TAR table-of-contents (additional entries may exist beyond the 68 parsed here).
- TAR end-of-archive zero blocks confirmation.
- Final/complete extraction of tail entries whose data may start in this chunk but end in next chunk.

### Chunk 2: `chunk-71f4bddbd67d-00002-of-00002`

# Chunk Research: `sources/base-system/cryptsetup/tests/tcrypt-images.tar.xz` (chunk-71f4bddbd67d-00002-of-00002)

## Scope
- Source file: `sources/base-system/cryptsetup/tests/tcrypt-images.tar.xz`
- Byte range analyzed: `262144-351900`
- Slice length: `89756` bytes
- This slice contains the terminal XZ stream structures (index + footer), so it is the file tail for the stream.

## Observed Data Characteristics
- Data is high-entropy binary content (estimated entropy: `7.997948` bits/byte), consistent with compressed payload bytes.
- Printable-byte ratio is `0.38247` (~38.25%), but printable characters are noise-like and do not form readable text/config.
- No plaintext APIs, option names, symbols, test-case names, or declarative config syntax are directly visible in this chunk.

## Visible APIs / Config / Data Structures
No source-level API or config schema is directly visible in plaintext. The visible structure is XZ container metadata at the end of this chunk.

### XZ index (absolute offsets `351848-351887`)
- Raw 40-byte index blob:
  - `00 05 f1 f3 05 80 80 80 0c b7 1d 80 80 80 0c da 2d 80 80 80 0c d6 85 08 80 80 80 0c f9 f7 06 80 c0 a6 0a 00 d0 69 b7 89`
- Parsed fields:
  - `indicator`: `0x00`
  - `record_count`: `5`
  - Records (`unpadded_size`, `uncompressed_size`):
    1. `(96753, 25165824)`
    2. `(3767, 25165824)`
    3. `(5850, 25165824)`
    4. `(131798, 25165824)`
    5. `(113657, 21602304)`
  - Padding before CRC: `1` byte (`00`)
  - Index CRC32 (stored LE): `0x89b769d0` (matches computed CRC32)
- Aggregate from parsed records:
  - Sum uncompressed bytes: `122265600`
  - Sum unpadded block bytes: `351825`

### XZ footer (absolute offsets `351888-351899`)
- Footer bytes:
  - `72 34 a0 91 09 00 00 00 00 04 59 5a`
- Parsed footer:
  - Footer CRC32 (stored LE): `0x91a03472` (matches computed CRC32 over footer fields)
  - Backward size raw: `9`  -> index size `40` bytes (`(9 + 1) * 4`)
  - Stream flags: `00 04`
  - Footer magic: `59 5a` (`YZ`)
- `00 04` implies XZ check type `CRC64` for blocks.

## Control Flow (Inferred)
No executable control flow is present in this binary chunk. Inferred data-processing flow for consumers:
1. XZ decoder reads compressed block bytes (most of this chunk).
2. Decoder parses terminal index (`record_count=5`) and validates index CRC32.
3. Decoder parses footer, validates footer CRC32 + `YZ` magic, and resolves index location via Backward Size.
4. Decompressed output (`.tar` payload) is handed to downstream tooling/tests.

## Dependencies (Observed/Implied)
- Directly observed dependency: any reader must implement XZ stream parsing (index/footer semantics) and CRC checks.
- Footer flags indicate block integrity check dependency on CRC64 support.
- Implied repository dependency: this artifact is a test fixture consumed by cryptsetup test tooling after decompression.

## Risks
- This chunk is predominantly opaque compressed payload; attempting semantic claims about tar members or cryptsetup test intent from this chunk alone is unreliable.
- Integrity sensitivity: corruption near the tail (index/footer) can make the stream undecodable even if most payload bytes are intact.
- Resource-amplification risk exists at extraction time (standard compressed-archive risk), but tar entry paths/content are not visible in this compressed slice.

## Unresolved Cross-Chunk References
- Chunk `00001-of-00002` is required to inspect stream header bytes and earlier block data.
- Tar member names, file paths, and test fixture semantics are not directly recoverable from this compressed tail chunk.
- Any per-test mapping (which image corresponds to which cryptsetup scenario) must be resolved from:
  - the other chunk,
  - decompressed tar contents,
  - or adjacent test scripts in repository.
- Do not generate merged per-file report here; this output is chunk-local only.

## Evidence Snapshot
- Range head bytes (`262144`): `45 78 f5 0e e4 05 6b fe 7a ae e5 af c9 c7 92 c8`
- Range tail bytes (`351868-351899`):
  - `0c d6 85 08 80 80 80 0c f9 f7 06 80 c0 a6 0a 00`
  - `d0 69 b7 89 72 34 a0 91 09 00 00 00 00 04 59 5a`
