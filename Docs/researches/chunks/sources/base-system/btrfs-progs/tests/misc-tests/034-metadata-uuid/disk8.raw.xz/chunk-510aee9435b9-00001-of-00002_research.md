# Chunk Research Report

- Worker slot: 32
- Chunk id: `chunk-510aee9435b9-00001-of-00002`
- Source: `sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/disk8.raw.xz`
- Byte range analyzed: `0-262144`
- Analysis scope: strict to this byte range, with partial in-memory decompression of only this chunk.

## 1) Visible APIs / Formats / Interfaces

This chunk is binary test data, not executable code. The visible interfaces are on-disk/binary formats consumed by external tools:

- `XZ` stream container (input file format)
- Decompressed payload appears to be a sparse raw disk image containing `Btrfs` filesystem metadata
- Btrfs superblock magic observed: `_BHRfS_M`

### XZ container evidence in this chunk

- Magic bytes at offset `0x00`: `FD 37 7A 58 5A 00` (valid XZ stream magic)
- Stream flags bytes at offsets `0x06-0x07`: `00 04`
- Stream-header CRC32 bytes at offsets `0x08-0x0B`: `E6 D6 B4 46`
- First block header starts at offset `0x0C`
  - Header size encoded byte: `0x02` => header size `12` bytes
  - Header bytes: `02 00 21 01 1C 00 00 00 10 CF 58 CC`

Notes:
- Partial decompression from this chunk succeeds but the stream does not end inside this range (`eof=False`), so XZ stream index/footer are expected in later bytes/chunks.

## 2) Visible Data / Configuration Artifacts

Partial decompression of this chunk alone yields `1,793,264,984` bytes of output (sparse-like, mostly zeros with localized metadata regions).

### Non-zero decompressed regions observed within first 80 MiB

Coalesced non-zero windows (start, end, size):

- `65536 - 69632` (4096)
- `1048576 - 1052672` (4096)
- `1060864 - 1069056` (8192)
- `1077248 - 1081344` (4096)
- `9437184 - 9441280` (4096)
- `9449472 - 9457664` (8192)
- `9465856 - 9474048` (8192)
- `9482240 - 9490432` (8192)
- `9498624 - 9506816` (8192)
- `9519104 - 9523200` (4096)
- `9531392 - 9539584` (8192)
- `9547776 - 9555968` (8192)
- `9564160 - 9572352` (8192)
- `9580544 - 9588736` (8192)
- `9596928 - 9601024` (4096)
- `67106173 - 67114365` (8192)

Interpretation: this is consistent with a sparse raw disk image containing metadata blocks at specific addresses.

### Btrfs superblock copies visible from this chunk-derived output

Two superblock signatures were found at decompressed offsets:

- `65536` (`0x00010000`)
- `67108928` (`0x04010000`)

These match known Btrfs superblock mirror spacing for low/medium offsets (64 KiB and 64 MiB + 64 KiB).

#### Parsed superblock fields (copy at `bytenr=65536`)

- `magic`: `_BHRfS_M`
- `csum[0:16]`: `1934c7b7000000000000000000000000`
- `fsid`: `853dc0e28e1d488d85301173bcfe0110`
- `bytenr`: `65536`
- `flags`: `68719476737` (`0x1000000001`)
- `generation`: `8`
- `root`: `30425088`
- `chunk_root`: `22036480`
- `log_root`: `0`
- `log_root_transid`: `0`
- `total_bytes`: `4294967296` (4 GiB)
- `bytes_used`: `131072`
- `root_dir_objectid`: `6`
- `num_devices`: `2`
- `sectorsize`: `4096`
- `nodesize`: `16384`
- `leafsize`: `16384`
- `stripesize`: `4096`
- `sys_chunk_array_size`: `129`
- `chunk_root_generation`: `5`
- `compat_flags`: `0`
- `compat_ro_flags`: `0`
- `incompat_flags`: `1345` (`0x541`)
- `csum_type`: `0`
- `root_level`: `0`
- `chunk_root_level`: `0`
- `log_root_level`: `0`

#### Parsed superblock fields (copy at `bytenr=67108864`)

Values are the same as above except expected superblock-location-specific fields/checksum:

- `csum[0:16]`: `b955ef79000000000000000000000000`
- `bytenr`: `67108864`

This consistency supports that both are valid mirrors of the same filesystem state.

### Metadata UUID related signal (inference)

- File path includes `tests/misc-tests/034-metadata-uuid/`.
- Superblock `incompat_flags = 0x541` includes bit `0x400`, which is consistent with the metadata-UUID feature being enabled.
- This is an inference from path + flag pattern; full confirmation of test intent requires surrounding test scripts (outside this chunk).

## 3) Control Flow (Data Flow) Observed

No executable control flow exists in this file chunk. The effective runtime data flow when used by test tooling is:

1. Test harness reads `.xz` bytes.
2. `xz/lzma` decompressor reconstructs raw disk-image bytes (sparse-like layout).
3. Btrfs tooling reads superblock mirrors at fixed offsets.
4. Metadata trees/chunk tree/system chunk array are consumed based on superblock pointers.

From this chunk alone, steps 1-3 are directly evidenced; step 4 is inferred from non-zero metadata regions and superblock pointers.

## 4) Dependencies

Implied dependencies to consume this chunk correctly:

- XZ/LZMA2 decoder compatible with XZ stream framing
- Btrfs on-disk format parser (e.g., btrfs-progs test/runtime tools)
- Little-endian binary decoding for superblock fields

Repository-context dependency (from path): this blob is a fixture used by btrfs-progs misc test `034-metadata-uuid`.

## 5) Risks / Caveats

- Chunk is incomplete with respect to the XZ stream end markers (`eof=False`), so integrity of full stream cannot be fully validated from this chunk alone.
- Parsed structures are based on partial decompression output generated only from this range; remaining compressed bytes may include additional metadata regions not yet visible.
- Superblock field mapping is based on standard Btrfs struct offsets; if fixture uses atypical layout/version nuances, some semantic interpretations could vary.
- `metadata_uuid` conclusion is probabilistic in this chunk-only context (strong signal, not standalone proof).

## 6) Unresolved Cross-Chunk References

Requires later chunk(s) to resolve:

- XZ stream index/footer and end-of-stream integrity checks
- Any additional decompressed data beyond what first chunk expands to in current partial decode context
- Validation of whether other Btrfs structures referenced by `root`/`chunk_root` are fully present/consistent
- Definitive test-scenario linkage (expected pre/post state) from adjacent test scripts and second chunk

## 7) Repro Notes (Chunk-local)

Local method used:

- Read only `bytes[0:262144]` from source
- Parse XZ header/block-header bytes directly
- Use `lzma.LZMADecompressor(format=FORMAT_XZ)` on chunk bytes only
- Scan decompressed output for `_BHRfS_M` signatures and parse superblock fields at fixed offsets

No web/network sources used.
