# Research: sources/base-system/zstd/contrib/seekable_format/zstd_seekable_compression_format.md

Source group: `group-009575-3dc83f3cfecd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/contrib/seekable_format/README.md`

- **Purpose**
  - High-level explainer of Zstd seekable format: split payload into independent frames plus a jump/seek table for random-access decompression.
- **Important knobs**
  - `maxFrameSize` is the central tuning parameter.
  - Tradeoff is explicit: smaller frames improve small-range read cost, but hurt compression ratio and enlarge seek-table overhead.
- **Dependencies / assumptions**
  - Assumes standard zstd decoder compatibility because data is still concatenated zstd frames; unaware decoders ignore seek-table metadata.
- **Integration role**
  - Serves as operator-facing guidance for API users choosing frame boundaries and access-pattern tuning.
- **Risks**
  - Mis-tuned frame size (especially `<1KB`) can severely degrade compression ratio.
  - Overly large frames reduce random-access benefit and raise decompression waste for tiny reads.
- **Study notes**
  - Keep this as the “why” doc; use header/API and format spec docs for exact behavior and wire format.

---

## `sources/base-system/zstd/contrib/seekable_format/zstd_seekable.h`

- **Purpose**
  - Public C API for creating/reading seekable zstd archives, plus direct seek-table extraction/access.
- **Important symbols / configuration**
  - Constants: `ZSTD_SEEKABLE_MAGICNUMBER`, `ZSTD_seekTableFooterSize`, `ZSTD_SEEKABLE_MAXFRAMES`, `ZSTD_SEEKABLE_MAX_FRAME_DECOMPRESSED_SIZE`.
  - Compressor lifecycle: `ZSTD_seekable_createCStream` → `initCStream` → `compressStream`/`endFrame` → `endStream` → `freeCStream`.
  - Raw table builder: `ZSTD_seekable_createFrameLog`, `logFrame`, `writeSeekTable`.
  - Decompressor lifecycle: `ZSTD_seekable_create` → `initBuff|initFile|initAdvanced` → `decompress|decompressFrame` → `free`.
  - Random-access introspection: frame count/offset/size getters and `offsetToFrameIndex`.
  - Advanced I/O abstraction: `ZSTD_seekable_customFile` with callback signatures.
- **Dependencies**
  - Depends on `zstd.h` types (`ZSTD_inBuffer`, `ZSTD_outBuffer`, stream APIs) and stdio (`FILE*`) for file mode.
- **Integration role**
  - Contract boundary between contrib implementation and clients; enables either high-level seekable decompression or low-level table-driven workflows.
- **Risks**
  - Callback contract is strict (`read` must read exactly `n`; seek semantics must match), otherwise IO/corruption failures.
  - Frame-index API mixes return styles (`size_t` error codes vs `unsigned long long` sentinel `ZSTD_SEEKABLE_FRAMEINDEX_TOOLARGE`), easy to misuse.
- **Study notes**
  - Read this first for lifecycle and allowed calling patterns; pair with `zstd_seekable_compression_format.md` for byte-level layout.

---

## `sources/base-system/zstd/contrib/seekable_format/zstd_seekable_compression_format.md`

- **Purpose**
  - Normative wire-format description of seekable archives and seek-table skippable frame layout.
- **Important format elements**
  - Archive: sequence of normal/skippable frames, ending with a skippable seek-table frame.
  - Seek-table frame fields:
    - `Skippable_Magic_Number = 0x184D2A5E`
    - `Frame_Size`
    - `Seek_Table_Entries` (`Compressed_Size`, `Decompressed_Size`, optional `Checksum`)
    - Footer (`Number_Of_Frames`, `Seek_Table_Descriptor`, `Seekable_Magic_Number = 0x8F92EAB1`)
  - Descriptor bits:
    - Bit 7: `Checksum_Flag`
    - Bits 6-2 reserved (must be 0 for compliant data handling)
    - Bits 1-0 unused/non-breaking future use.
- **Dependencies**
  - Explicitly builds on zstd skippable frame semantics and XXH64 checksum truncation (LSB 32 bits).
- **Integration role**
  - Source of truth for encoder/decoder interoperability and future-compatibility decisions.
- **Risks**
  - Decoder interoperability issues if reserved bits are not validated properly.
  - Footer magic must be true file tail; trailing bytes would break table discovery.
- **Study notes**
  - Version is `0.1.0 (11/04/17)`; implementation should be checked for any behavior beyond this doc (e.g., defensive checks/errors).

---

## `sources/base-system/zstd/contrib/seekable_format/zstdseek_compress.c`

- **Purpose**
  - Implements seekable archive writing: frame logging during streaming compression, then serialized seek-table emission.
- **Important symbols / behavior**
  - Internal structs:
    - `framelogEntry_t` (`cSize`, `dSize`, `checksum`)
    - `ZSTD_frameLog_s` dynamic entry vector + partial-write state (`seekTablePos`, `seekTableIndex`)
    - `ZSTD_seekable_CStream_s` wraps `ZSTD_CStream`, frame counters, checksum state, max frame size.
  - Frame/log lifecycle:
    - `ZSTD_seekable_initCStream` resets counters and validates `maxFrameSize <= ZSTD_SEEKABLE_MAX_FRAME_DECOMPRESSED_SIZE`.
    - `ZSTD_seekable_compressStream` enforces per-frame decompressed cap and updates running sizes/checksum.
    - `ZSTD_seekable_endFrame` flushes stream, logs frame metadata, resets context for next frame.
  - Seek-table serialization:
    - `ZSTD_seekable_writeSeekTable` writes skippable header, per-frame entries, footer descriptor byte, terminal magic.
    - Supports resumable writes to small output buffers via `seekTablePos`/`seekTableIndex`.
- **Dependencies**
  - Uses static-linking zstd internals (`ZSTD_CCtx_reset`, params) and xxhash (`XXH64_*`); uses `mem.h` LE writers.
- **Integration role**
  - Producer-side implementation backing public API in `zstd_seekable.h`; enables both single-stream and externally parallelized frame assembly (via frame log API).
- **Risks**
  - 32-bit per-frame stored sizes (`U32`) impose hard bounds; mis-sized frames return explicit errors.
  - Partial-output handling is stateful; callers must keep invoking `endStream` until `0`.
  - Checksum correctness depends on exact streamed-byte accounting.
- **Study notes**
  - Key mental model: normal zstd frames are emitted first; seek table is appended last as skippable metadata.

---

## `sources/base-system/zstd/contrib/seekable_format/zstdseek_decompress.c`

- **Purpose**
  - Implements seek-table loading and random-access decompression across file, memory, or custom I/O backends.
- **Important symbols / behavior**
  - Portability config:
    - Large-file macros and `LONG_SEEK` abstraction for >2GB seeks across POSIX/MSVC/MinGW variants.
  - I/O adapters:
    - `ZSTD_seekable_read/seek_FILE`, `ZSTD_seekable_read/seek_buff`, and generic `ZSTD_seekable_customFile`.
  - Seek-table model:
    - `seekEntry_t` holds cumulative `cOffset`, `dOffset`, optional checksum.
    - `ZSTD_seekable_loadSeekTable` parses footer, validates seekable magic and reserved bits, checks skippable frame header/size, builds cumulative offsets.
  - Access logic:
    - `ZSTD_seekTable_offsetToFrameIndex` uses binary search.
    - `ZSTD_seekable_decompress` seeks to target frame, may discard prefix output until requested offset, verifies per-frame checksum when enabled, and supports continuation optimization (`curFrame`, `decompressedOffset`).
    - `ZSTD_seekable_decompressFrame` is size-checked frame-specific wrapper.
- **Dependencies**
  - zstd streaming decode APIs (`ZSTD_DStream`, `ZSTD_decompressStream`, resets), xxhash, endian helpers from `mem.h`.
- **Integration role**
  - Consumer-side engine for the API declared in `zstd_seekable.h`; central for efficient subrange reads and metadata queries.
- **Risks**
  - Strict callback/read guarantees: short reads are hard errors (`seekableIO`).
  - Corruption detection relies on footer/header consistency and optional checksum; malformed tables can fail with `prefix_unknown`/`corruption_detected`.
  - Progress guard (`ZSTD_SEEKABLE_NO_OUTPUT_PROGRESS_MAX`) avoids decode stalls but may surface IO/decode edge issues as generic seekable IO failures.
- **Study notes**
  - Understand cumulative-offset table design: extra sentinel entry (`numFrames + 1`) simplifies size computation and range checks across APIs.

