# Research: sources/base-system/zstd/doc/educational_decoder/zstd_decompress.h

Source group: `group-009581-aecf9ae9bacf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/doc/educational_decoder/.gitignore`
- **Purpose**: Ignores local build artifact `harness`.
- **Important config/symbols**: Single ignore entry: `harness`.
- **Dependencies**: Tied to `Makefile` target output name.
- **Integration role**: Keeps generated binary out of source control during local testing.
- **Risks**: If output name changes, ignore rule can go stale.
- **Study notes**: Minimal, intentional ignore surface; no wildcard overreach.

## `sources/base-system/zstd/doc/educational_decoder/Makefile`
- **Purpose**: Build/test driver for educational decoder and harness.
- **Important config/symbols**:
  - `ZSTD ?= zstd` expects CLI tool installed.
  - `DIFF` switches to `gdiff` on SunOS.
  - `HARNESS_FILES=*.c` compiles all C files in directory into one binary.
  - `DEBUGFLAGS=-g -DZSTD_DEBUG=1`; strict warning set and `-std=c99`.
  - Optional macro controls can be injected via `MOREFLAGS` (e.g., `ZDEC_NO_MESSAGE`, `ZDEC_NO_DICTIONARY`).
- **Dependencies**:
  - External: `zstd` executable, C toolchain, pthread support.
  - Internal: `harness.c`, `zstd_decompress.c`, `zstd_decompress.h`, plus README for test corpus.
- **Integration role**: Provides reproducible local validation for plain and dictionary decompression paths.
- **Risks**:
  - `HARNESS_FILES=*.c` may unintentionally include extra C files if added.
  - Include paths rely on external vars (`ZSTDDIR`, `PRGDIR`) but local build may still work only because files are co-located.
- **Study notes**: `test` target is valuable as executable documentation of expected decoder behavior and dictionary flow.

## `sources/base-system/zstd/doc/educational_decoder/README.md`
- **Purpose**: Defines scope: educational, self-contained C99 decoder aligned with Zstd format spec.
- **Important config/symbols**:
  - Compile-time size/features toggles: `ZDEC_NO_MESSAGE`, `ZDEC_NO_DICTIONARY`.
  - Harness usage: `harness <input-file> <output-file> [dictionary]`.
- **Dependencies**:
  - Zstd format spec link.
  - Mentions `tests/decodecorpus` as companion generator for valid frames.
- **Integration role**: Sets correctness expectations (non-streaming, no checksum handling) and learning goals.
- **Risks**: Readers may over-assume production readiness; README explicitly limits feature coverage.
- **Study notes**: Key conceptual anchor before reading `zstd_decompress.c`; especially note requirement for known decompressed size.

## `sources/base-system/zstd/doc/educational_decoder/harness.c`
- **Purpose**: Simple file-based CLI wrapper around decompressor (with optional dictionary).
- **Important config/symbols**:
  - `MAX_COMPRESSION_RATIO` fallback when frame size is absent.
  - `MAX_OUTPUT_SIZE` hard cap at 1 GiB.
  - Uses `create_dictionary()`, `parse_dictionary()`, `ZSTD_decompress_with_dict()`, `free_dictionary()`.
- **Dependencies**:
  - Standard C I/O + allocation.
  - Public decoder API from `zstd_decompress.h`.
- **Integration role**: Practical executable for manual and `make test` validation.
- **Risks**:
  - `write_file()` uses `fwrite(..., size, ...)` in loop instead of remaining bytes; partial-write handling is incorrect and can overrun source pointer on retries.
  - `read_file()` relies on `ftell()` without error checks; large/non-seekable file behavior is brittle.
  - Process exits on any error; no recoverable error channel.
- **Study notes**: Good map of intended API lifecycle (read input/dict → parse dict → decompress → cleanup), but not hardened I/O code.

## `sources/base-system/zstd/doc/educational_decoder/zstd_decompress.c`
- **Purpose**: Full educational implementation of single-frame Zstd decompression, including literals, sequences, Huffman, FSE, and dictionary support.
- **Important symbols/configuration**:
  - Global behavior macros: `ERROR`, `CORRUPTION`, `OUT_SIZE`, `INP_SIZE`; optional `ZDEC_NO_MESSAGE`, `ZDEC_NO_DICTIONARY`.
  - Format constants: `ZSTD_MAGIC_NUMBER`, `ZSTD_BLOCK_SIZE_MAX`, `HUF_MAX_BITS`, `FSE_MAX_ACCURACY_LOG`.
  - Public API impl: `ZSTD_decompress`, `ZSTD_decompress_with_dict`, `ZSTD_get_decompressed_size`, dictionary lifecycle functions.
  - Core data structures: `istream_t`, `ostream_t`, `frame_header_t`, `frame_context_t`, `dictionary_s`, `HUF_dtable`, `FSE_dtable`, `sequence_command_t`.
- **Dependencies**:
  - Standard C libs only (`stdint.h`, `stdlib.h`, `stdio.h`, `string.h`).
  - Header contract in `zstd_decompress.h`.
  - Spec-driven algorithms for frame parsing, Huffman canonical tables, FSE distribution/state decoding.
- **Integration role**:
  - Acts as standalone reference decoder for learning and testing.
  - Supplies both raw decompression path and parsed-dictionary-assisted path.
  - Enables harness and Makefile tests to validate format-level behavior.
- **Risks**:
  - Error strategy is `exit(1)` from deep internals; unsuitable for library embedding.
  - Assumes single frame; no concatenated frame streaming semantics.
  - Skips checksum verification (just advances input).
  - `parse_dictionary()` zeroes struct before freeing prior allocations; reusing a populated `dictionary_t` without external cleanup can leak memory.
  - Educational implementation prioritizes clarity over performance (e.g., byte-wise match copy, repeated scans like `highest_set_bit`).
- **Study notes**:
  - File is organized top-down by format layers (frame → block → literals/sequences → entropy primitives), which mirrors the spec and is ideal for guided reading.
  - `IO_*` wrappers are central safety abstraction; understanding alignment/bit-offset invariants is key.
  - Repeat-offset logic and reverse-bitstream decoding (`STREAM_read_bits`) are the most subtle correctness areas.

## `sources/base-system/zstd/doc/educational_decoder/zstd_decompress.h`
- **Purpose**: Public API surface for decompression and dictionary management.
- **Important config/symbols**:
  - Opaque type: `dictionary_t` (`struct dictionary_s` hidden in `.c`).
  - API: `ZSTD_decompress`, `ZSTD_decompress_with_dict`, `ZSTD_get_decompressed_size`, `create_dictionary`, `parse_dictionary`, `free_dictionary`.
- **Dependencies**: Only `<stddef.h>` for `size_t`.
- **Integration role**: Encapsulates internals and exposes a compact C interface used by `harness.c`.
- **Risks**:
  - API docs imply dictionary optionality, but implementation behavior is strict and process-aborting on many invalid inputs.
  - No explicit error-code contract; callers must tolerate abort-on-error semantics.
- **Study notes**: Header intentionally minimal; most behavioral constraints are enforced in implementation and README rather than type system.

