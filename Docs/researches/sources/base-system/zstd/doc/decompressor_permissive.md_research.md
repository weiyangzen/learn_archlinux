# Research: sources/base-system/zstd/doc/decompressor_permissive.md

Source group: `group-009580-e50c13d73d56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/doc/README.md`
- **Purpose**: Entry-point index for zstd documentation; tells implementers where canonical API docs and format spec live.
- **Important symbols/config**: Points to `zstd_manual.html` (API) and `zstd_compression_format.md` (format compliance contract).
- **Dependencies**: References `educational_decoder` and `tests/decode_corpus` for decoder implementation and conformance testing.
- **Integration role**: Navigation hub tying together normative spec, practical API docs, and test tooling for third-party ports.
- **Risks**: Easy to miss because it is just an index; but skipping linked docs can cause non-compliant encoder/decoder behavior.
- **Study notes**: Use this file as the reading order anchor: spec first (`zstd_compression_format.md`), then API (`zstd_manual.html`), then corpus/decoder resources.

## FILE: `sources/base-system/zstd/doc/decompressor_errata.md`
- **Purpose**: Tracks known historical bugs where the decompressor rejected **valid** zstd frames.
- **Important symbols/config**: Each issue records last affected version, affected component (library/CLI), whether reference compressor emitted it, and a repro frame.
- **Dependencies**: Cross-links golden repro assets under `tests/golden-decompression/`, historical compressor workarounds in `lib/compress/zstd_compress.c`, and spec-change PRs (notably PR#1689).
- **Integration role**: Compatibility matrix for anyone handling old compressed data or validating decoder behavior across zstd versions.
- **Risks**:  
  - Valid frames may fail on older deployments (e.g., v1.5.2, v1.5.5).  
  - “Never produced by reference compressor” can still appear from third-party encoders/fuzzed/transcoded data.  
  - Magicless format bugs in <=1.5.5 can break production recovery workflows.
- **Study notes**: Prioritize version-aware decoding tests around boundary cases: `nbSeq==0` 2-byte form, `Compressed_Block` at exactly 128 KiB, empty literals+sequences compressed blocks, first-block RLE edge, tiny FSE tables, and magicless frames.

## FILE: `sources/base-system/zstd/doc/decompressor_permissive.md`
- **Purpose**: Documents cases where older decoders accepted formally invalid frames (best-effort corruption detection tradeoff).
- **Important symbols/config**: Listed cases: truncated Huffman initial states, computed `offset == 0`, non-zero reserved bits in sequence mode byte.
- **Dependencies**: Implicitly tied to format invariants in `zstd_compression_format.md`; version cutovers tighten validation.
- **Integration role**: Security/correctness guidance for strictness expectations when upgrading or auditing decoder behavior.
- **Risks**:  
  - Older permissive behavior can mask corruption until checksum or downstream failures.  
  - Behavioral changes across versions may look like regressions if tests encode legacy permissiveness.
- **Study notes**: Treat v1.5.6+ as stricter baseline; add negative tests for reserved bits, invalid repeat-offset derivations, and truncated Huffman state encodings.

## FILE: `sources/base-system/zstd/doc/zstd_compression_format.md`
- **Purpose**: Normative specification of zstd frame/block/entropy/dictionary format (version **0.4.5, 2026-05-14**).
- **Important symbols/config**:
  - Frame structure: `Magic_Number` (`0xFD2FB528`), variable `Frame_Header`, `Data_Block`s, optional checksum.
  - Header bits: `Frame_Content_Size_flag`, `Single_Segment_flag`, `Reserved_bit` (must be 0), `Dictionary_ID_flag`.
  - Block model: `Raw_Block`, `RLE_Block`, `Compressed_Block`, `Reserved`.
  - Hard limits: `Block_Maximum_Size = min(Window_Size, 128 KiB)`.
  - Sequence coding: LL/ML/Offset symbol modes (`Predefined`, `RLE`, `FSE_Compressed`, `Repeat`) and reverse-read FSE/Huffman bitstreams.
  - Repeat-offset rules, including `literals_length==0` special case and invalid `repeat1-1 == 0`.
  - Dictionary format with magic `0xEC30A437`, entropy tables, and initial repeat offsets.
- **Dependencies**: Relies on xxHash-64 for content checksum; references FSE/ANS concepts and Huffman coding mechanics; aligned with reference implementation behavior and decode corpus tooling.
- **Integration role**: Primary compliance contract for any independent encoder/decoder implementation and interoperability testing.
- **Risks**:
  - Bit-level parsing errors (little-endian bitfields, reverse bitstream traversal, padding/end-bit handling).
  - Mis-handled reserved bits/modes causing silent divergence from spec.
  - Offset-history update mistakes can produce subtle corruption.
  - Memory-safety pressure from large `Window_Size`; decoder must enforce resource limits.
- **Study notes**: Implement in layers: frame header parser -> block parser -> literals -> sequences -> execution; validate against Appendix A predefined FSE tables and cross-check historical clarifications in “Version changes”.

## FILE: `sources/base-system/zstd/doc/zstd_manual.html`
- **Purpose**: Generated API manual for `zstd.h` (title indicates **zstd 1.5.7 Manual**), covering stable + static-only experimental APIs.
- **Important symbols/config**:
  - Core APIs: `ZSTD_compress`, `ZSTD_decompress`, context APIs (`ZSTD_CCtx`, `ZSTD_DCtx`), streaming APIs (`ZSTD_compressStream2`, `ZSTD_decompressStream`).
  - Error/content-size helpers: `ZSTD_isError`, `ZSTD_getErrorName`, `ZSTD_getFrameContentSize`, `ZSTD_CONTENTSIZE_UNKNOWN/ERROR`.
  - Parameter systems: `ZSTD_cParameter`, `ZSTD_dParameter`, bounds getters, reset directives.
  - Dictionary APIs: one-shot dict, prepared `CDict`/`DDict`, sticky dictionary/prefix advanced APIs.
  - Frame/header utilities: `ZSTD_getFrameHeader`, `ZSTD_findDecompressedSize`, `ZSTD_decompressBound`, skippable-frame helpers.
  - Experimental/static-only: magicless format controls, sequence APIs, advanced tuning knobs.
- **Dependencies**: Generated from `zstd.h`; references semantic behavior tied to format doc and compile-time capabilities (e.g., `ZSTD_MULTITHREAD`, `ZSTD_STATIC_LINKING_ONLY`).
- **Integration role**: Practical integration contract for applications embedding libzstd; maps spec concepts to concrete C interfaces and lifecycle rules.
- **Risks**:
  - Mixing deprecated APIs with modern flows can cause maintenance and behavior issues.
  - Misunderstanding sticky parameters/dictionary lifetime/reference-vs-copy semantics can cause bugs/UAF.
  - Multithreaded mode (`nbWorkers>=1`) changes blocking/progress assumptions.
  - Experimental APIs are unstable; unsafe for dynamic-link ABI expectations.
- **Study notes**: Prefer modern path: `CCtx/DCtx` + `*_setParameter` + `compress2`/`compressStream2`; use deprecated sections only for legacy compatibility analysis.

