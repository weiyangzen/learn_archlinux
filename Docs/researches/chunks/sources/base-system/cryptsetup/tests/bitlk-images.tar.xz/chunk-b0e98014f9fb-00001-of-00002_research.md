# Chunk Research Report

- Worker slot: `56`
- Chunk id: `chunk-b0e98014f9fb-00001-of-00002`
- Source path: `sources/base-system/cryptsetup/tests/bitlk-images.tar.xz`
- Byte range analyzed: `0-262144` (262,144 bytes)
- Research scope note: Findings are derived only from this byte range.

## 1) Visible format/API surface in this chunk

### Container/signature observations
- File starts with XZ magic bytes `fd 37 7a 58 5a 00` (`\xFD7zXZ\0`) at offset `0`.
- XZ stream flags bytes in this chunk: `00 04` (CRC32 stream check type in standard XZ flag encoding).
- XZ stream header CRC32 field bytes: `e6 d6 b4 46`.
- End-of-stream structures (index/footer) are not present within this compressed chunk range.

### Decompression behavior from this chunk only
- Decompressing bytes `0..262143` yields `524,890` bytes of output.
- Decoder state is incomplete (`eof=False`), confirming this is not enough compressed data for full archive decoding.
- No `unused_data` was produced, so the decoder is still in-stream at chunk end.

### Tar format surface visible in decompressed prefix
- Decompressed output begins with a valid tar header for directory `bitlk-images/`.
- Tar headers are in ustar format (`ustar` magic visible in first header block).
- Multiple entries in this prefix use typeflag `S` (GNU sparse file representation), indicating image payload members are sparse-aware in tar metadata.

## 2) Visible data/configuration content in this chunk

### Tar members parsed from the decompressed prefix
The following entries are fully visible in chunk-local decompressed output unless marked PARTIAL:

1. `bitlk-images/` (dir, type `5`, size `0`)
2. `bitlk-images/AA80A52B-9B66-47AE-B097-33F536FFBB07.BEK` (type `0`, size `180`)
3. `bitlk-images/bitlk-aes-xts-128-smart-card.img` (type `S`, size `36864`)
4. `bitlk-images/bitlk-aes-xts-128-new-entry.img` (type `S`, size `36864`)
5. `bitlk-images/bitlk-aes-xts-128-two-recovery.img` (type `S`, size `36864`)
6. `bitlk-images/bitlk-aes-cbc-256.img` (type `S`, size `36864`)
7. `bitlk-images/4381F759-C4F8-4DE0-BB61-FC33A831BDA5.BEK` (type `0`, size `156`)
8. `bitlk-images/bitlk-aes-cbc-elephant-128.img` (type `S`, size `36864`)
9. `bitlk-images/images.conf` (type `0`, size `7396`)
10. `bitlk-images/bitlk-aes-xts-128-startup-key.img` (type `S`, size `36864`)
11. `bitlk-images/bitlk-aes-xts-128-4k.img` (type `S`, size `40960`)
12. `bitlk-images/bitlk-aes-xts-128-unicode.img` (type `S`, size `36864`)
13. `bitlk-images/bitlk-aes-cbc-128-4k.img` (type `S`, size `40960`)
14. `bitlk-images/bitlk-togo-aes-cbc-128.img` (type `S`, size `24576`)
15. `bitlk-images/bitlk-aes-xts-256.img` (type `S`, size `36864`)
16. `bitlk-images/bitlk-aes-xts-128-clearkey-only.img` (type `S`, size `36864`)
17. `bitlk-images/bitlk-togo-aes-xts-128.img` (type `S`, size `24576`)
18. `bitlk-images/bitlk-aes-xts-128-eow.img` (type `S`, size `28672`)
19. `bitlk-images/bitlk-aes-xts-128.img` (type `S`, size `36864`) - PARTIAL (data end beyond available decompressed bytes)

### `images.conf` visible schema and keys
`bitlk-images/images.conf` is fully present in this chunk and defines per-image test vectors/config sections. Visible key schema across sections:

- `CIPHER`
- `GUID`
- `PW`
- `PW_VMK_GUID`
- `RP`
- `RP_VMK_GUID`
- `UUID`
- `SHA256SUM`
- Variant-specific keys: `SK_VMK_GUID`, `SC_VMK_GUID`, `CLEARKEY_VMK_GUID`, `RP2`, `RP2_VMK_GUID`

Visible section names in this chunk include (not limited to):

- `bitlk-aes-cbc-128`
- `bitlk-aes-cbc-256`
- `bitlk-aes-xts-128`
- `bitlk-aes-xts-256`
- `bitlk-aes-cbc-elephant-128`
- `bitlk-aes-cbc-elephant-256`
- `bitlk-togo-aes-cbc-128`
- `bitlk-togo-aes-xts-128`
- `bitlk-partially-encrypted-aes-cbc-128`
- `bitlk-aes-xts-128-new-entry`
- `bitlk-aes-xts-128-smart-card`
- `bitlk-aes-xts-128-eow`
- `bitlk-aes-cbc-128-4k`
- `bitlk-aes-xts-128-4k`
- `bitlk-aes-xts-128-startup-key`
- `bitlk-aes-xts-128-startup-key-win11`
- `bitlk-aes-xts-128-two-recovery`
- `bitlk-aes-xts-128-unicode`
- `bitlk-aes-xts-128-crc`
- `bitlk-aes-xts-128-clearkey-only`
- `bitlk-aes-xts-128-first-recovery`

### Notable content details
- Cipher modes represented in visible config: `aes-cbc-eboiv`, `aes-xts-plain64`, `aes-cbc-elephant`.
- Multiple auth/recovery patterns are encoded: password-based (`PW`), recovery-password (`RP`), startup key (`SK_VMK_GUID`), smart card (`SC_VMK_GUID`), and clear key (`CLEARKEY_VMK_GUID`).
- Some sections intentionally have blank values (for example `PW=` in startup-key/smart-card-related cases, empty `UUID`/`SHA256SUM` for selected scenarios), implying negative/edge-case fixtures.
- `bitlk-aes-xts-128-unicode` includes non-ASCII password content (`anaconda£`), signaling Unicode handling coverage.

### `.BEK` binary artifacts visible
- `AA80A52B-9B66-47AE-B097-33F536FFBB07.BEK` and `4381F759-C4F8-4DE0-BB61-FC33A831BDA5.BEK` are fully present.
- Byte patterns include UTF-16LE fragments (e.g., `45 00 78 00 74 00 65 00` -> `Exte`), consistent with structured Windows/BitLocker key-package style binary metadata.

## 3) Control flow implications (consumer-side)

No executable code is inside this chunk, but observed data implies this workflow in cryptsetup tests:

1. Decompress `bitlk-images.tar.xz` via XZ decoder.
2. Extract tar members (including sparse image entries).
3. Read `images.conf` as scenario matrix.
4. For each section, attempt BitLocker unlock/metadata validation against corresponding image and credential material (`PW`, `RP`, startup key `.BEK`, smart card identifiers, clear key GUIDs).
5. Validate expected identity/integrity fields (`GUID`, `UUID`, optionally `SHA256SUM`).

## 4) Dependencies inferred from this chunk

- Compression dependency: XZ/LZMA decompressor (`liblzma`/`xz` tooling).
- Archive dependency: tar reader supporting ustar and GNU sparse entries (type `S`).
- Test harness dependency (inferred from content): parser for `images.conf` INI-like sections and keys.
- Functional domain dependency: BitLocker/BitLK metadata handling in cryptsetup test stack, including multiple protector types (password/recovery/startup-key/smart-card/clear-key).

## 5) Risks and integrity concerns

- Chunk-local limitation: full XZ integrity cannot be asserted without later bytes containing stream tail/index/footer.
- Tar completeness risk: final listed entry `bitlk-aes-xts-128.img` is partial in this chunk; downstream tests depending on trailing members cannot be confirmed yet.
- Sparse tar handling risk: consumers that do not correctly interpret tar type `S` may mis-materialize image fixtures.
- Configuration edge-case risk: blank fields and Unicode password scenarios require explicit parser and encoding correctness in the test harness.
- Evidence scope risk: findings reflect only compressed bytes in range `0-262144`; additional members/metadata may exist in chunk 2.

## 6) Unresolved cross-chunk references

Items requiring `chunk-b0e98014f9fb-00002-of-00002`:

- Completion of `bitlk-images/bitlk-aes-xts-128.img` payload and any subsequent tar entries.
- XZ stream index/footer/check bytes needed for full-stream integrity conclusion.
- Confirmation whether additional tar members (or end-of-archive zero blocks) exist beyond this chunk-local decompressed prefix.
- Any trailing metadata that could alter inferred fixture inventory.

## 7) Reproducible chunk-local evidence snippets

- Compressed magic and flags at file start:
  - `fd377a585a000004e6d6b446...`
- Decompressed tar first entry header starts with ASCII `bitlk-images/` and includes `ustar` marker.
- Chunk-only decompression metrics:
  - `decompressed_len=524890`
  - `eof=False`
- Partial member boundary indicating cross-chunk dependency:
  - `bitlk-images/bitlk-aes-xts-128.img` data span `517120..553984` while available decompressed output ends at `524890`.
