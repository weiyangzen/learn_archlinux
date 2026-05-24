# Research: sources/base-system/zstd/lib/decompress/huf_decompress_amd64.S

Source group: `group-009591-7bad19d6589f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/lib/decompress/huf_decompress.c`

- **Purpose**: Core Huffman decompression engine for zstd literals, including table construction (`HUF_readDTableX1_wksp`, `HUF_readDTableX2_wksp`) and decode paths for 1-stream / 4-stream and X1 (single-symbol) / X2 (double-symbol) modes.
- **Important symbols/config**: `HUF_DECODER_FAST_TABLELOG=11`; `HUF_ENABLE_FAST_DECODE`; `HUF_FORCE_DECOMPRESS_X1/X2`; `DYNAMIC_BMI2`; `HUF_flags_bmi2`, `HUF_flags_disableAsm`, `HUF_flags_disableFast`; `DTableDesc` metadata (`tableType`, `tableLog`).
- **Dependencies**: `bitstream.h` (`BIT_*`), `huf.h`, `fse.h`, low-level memory/bits helpers (`MEM_*`, `ZSTD_countTrailingZeros64`, `ZSTD_highbit32`), error macros.
- **Integration role**: Called by zstd decompression and dictionary entropy loading to decode Huffman-coded literals. Fast C/ASM loops are selected at runtime based on CPU/features/flags, then tail decoding falls back to generic `BIT_DStream_t` path for correctness.
- **Risks**: Complex pointer/bit invariants in fast loops (`ip/op/bits` synchronization), architecture assumptions (64-bit little-endian for fast path), many compile-time/runtime dispatch combinations, and corruption detection depends on subtle bounds checks.
- **Study notes**: Track flow `HUF_DecompressFastArgs_init -> fast loop -> HUF_initRemainingDStream -> HUF_decodeStreamX{1,2}`; compare X1 vs X2 table layout and why `tableLog==11` gates fast loop eligibility; review `HUF_selectDecoder()` heuristic table for perf tradeoffs.

## FILE: `sources/base-system/zstd/lib/decompress/huf_decompress_amd64.S`

- **Purpose**: Hand-written x86_64 BMI2 assembly fast loops for Huffman 4X1 and 4X2 decoding (`HUF_decompress4X{1,2}_usingDTable_internal_fast_asm_loop`).
- **Important symbols/config**: Built only when `ZSTD_ENABLE_ASM_X86_64_BMI2`; dual symbol export for Darwin/Linux (`_HUF_*` and `HUF_*`); `LOCAL_LABEL` abstraction for assembler syntax differences.
- **Dependencies**: Consumes `HUF_DecompressFastArgs` memory layout from C code; relies on BMI2 instructions (`shrx`, `shlx`) and bit-scan (`bsfq`).
- **Integration role**: Plugged in from `huf_decompress.c` when asm is enabled and runtime flags allow it; updates `ip/op/bits` back into args for shared tail decode and validation in C.
- **Risks**: Tight coupling to struct offsets and calling conventions; hard-to-maintain manual register/stack discipline; portability guarded by preprocessor but subtle ABI mismatch would be catastrophic.
- **Study notes**: Verify C and ASM agree on `HUF_DecompressFastArgs` field offsets; inspect `compute_olimit` logic parity with C fast loops; focus on corruption early-exit checks (`ip1<ip0`, etc.).

## FILE: `sources/base-system/zstd/lib/decompress/zstd_ddict.c`

- **Purpose**: Internal implementation of decompression dictionary object (`ZSTD_DDict`) lifecycle, storage mode (by-ref/by-copy), dictionary parsing, and transfer of prepared entropy/state into `ZSTD_DCtx`.
- **Important symbols/config**: `struct ZSTD_DDict_s` fields (`dictBuffer`, `dictContent`, `dictSize`, `entropy`, `dictID`, `entropyPresent`, `cMem`); `ZSTD_loadEntropy_intoDDict`; `ZSTD_copyDDictParameters`.
- **Dependencies**: Allocation layer (`ZSTD_customMalloc/Free`), dictionary parsing in decompressor (`ZSTD_loadDEntropy`), Huffman table initialization (`hufTable[0]` bootstrap value).
- **Integration role**: Pre-digested dictionary path used by high-level decompression APIs for lower startup cost and reusable entropy tables.
- **Risks**: Lifetime correctness for by-reference dictionaries, partial/invalid dictionary handling (`fullDict` vs content-only behavior), and static ddict alignment/size constraints.
- **Study notes**: Follow create/init/free variants and when dict bytes are copied vs referenced; check how `entropyPresent` changes downstream decode behavior (`litEntropy/fseEntropy` flags).

## FILE: `sources/base-system/zstd/lib/decompress/zstd_ddict.h`

- **Purpose**: Internal ddict header exposing helper accessors and parameter-copy routine beyond public `zstd.h` API.
- **Important symbols/config**: `ZSTD_DDict_dictContent`, `ZSTD_DDict_dictSize`, `ZSTD_copyDDictParameters`.
- **Dependencies**: `zstd.h` public types; `zstd_deps.h` for `size_t`.
- **Integration role**: Bridge between decompression core and ddict internals while keeping struct definition private to `zstd_ddict.c`.
- **Risks**: Minimal; correctness depends on matching internal `ZSTD_DCtx` expectations.
- **Study notes**: Use this file to map public ddict API to internal state transfer points in `zstd_decompress.c`.

## FILE: `sources/base-system/zstd/lib/decompress/zstd_decompress.c`

- **Purpose**: Main zstd decompression implementation: context lifecycle, frame/header parsing, block decode loop, dictionary integration, multi-frame/skippable handling, and streaming state machine.
- **Important symbols/config**: compile-time knobs (`ZSTD_HEAPMODE`, `ZSTD_LEGACY_SUPPORT`, `ZSTD_MAXWINDOWSIZE_DEFAULT`, `ZSTD_NO_FORWARD_PROGRESS_MAX`); streaming stages (`zdss_*`, `ZSTDds_*`); multi-ddict feature (`ZSTD_DDictHashSet`, `ZSTD_d_refMultipleDDicts`); parameter setters/getters.
- **Dependencies**: block decoder (`zstd_decompress_block.h`), ddict internals (`zstd_ddict.h`), entropy decoders (`huf.h`, `fse.h`), checksums (`xxhash`), legacy decoder (optional).
- **Integration role**: Top-level entrypoint backing one-shot and streaming APIs (`ZSTD_decompress*`, `ZSTD_decompressStream*`), orchestrating dictionary selection, frame validation, buffer management, and checksum verification.
- **Risks**: High complexity in stream state transitions and buffered/stable output modes; correctness/security-sensitive parsing (frame/block sizes, skippable frames, window limits); multi-dict hash probing/resize behavior must remain consistent with dict IDs and lifetime ownership.
- **Study notes**: Read in layers: (1) frame parsing (`ZSTD_getFrameHeader_advanced`, `ZSTD_decodeFrameHeader`), (2) block loop (`ZSTD_decompressFrame`), (3) stream machine (`ZSTD_decompressContinue`, `ZSTD_decompressStream`), (4) dictionary paths (`ZSTD_loadDEntropy`, `ZSTD_decompressBegin_usingDDict`, multi-ddict selection).

