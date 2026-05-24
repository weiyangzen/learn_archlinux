# Research: sources/base-system/zstd/contrib/seqBench/seqBench.c

Source group: `group-009578-5dd6b016c874`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/contrib/seqBench/Makefile`

**Purpose**
Builds the `seqBench` contrib utility by compiling local benchmark sources plus selected shared sources from `programs/` and `lib/common/`, and linking against static `libzstd.a`.

**Important symbols / configuration**
- `PROGDIR = ../../programs`, `LIBDIR = ../../lib`: pulls code from core zstd tree.
- `LIBZSTD = $(LIBDIR)/libzstd.a`: static library dependency.
- `CPPFLAGS += -I...`: includes `lib`, `lib/common`, `lib/dictBuilder`, and `programs` headers.
- `CFLAGS ?= -O3 -g`, `CFLAGS += -std=gnu99`: optimized debug-capable GNU C99 build.
- `DEBUGFLAGS`: strict warning set (`-Wall -Wextra ... -Wformat=2 ...`), then appended to `CFLAGS`.
- `$(LIBZSTD)` target invokes nested make in `lib/` with inherited `CFLAGS`.

**Dependencies**
- Internal sources: `benchfn.c`, `timefn.c`, `datagen.c`, `util.c`, `xxhash.c`, `seqBench.c`.
- Internal library build: `../../lib/libzstd.a`.
- Toolchain: `CC`, `MAKE`, standard Unix make environment.

**Integration role**
- Acts as a standalone contrib build entry, but tightly coupled to zstd repository layout (`../../programs`, `../../lib`).
- Reuses production library and utility code instead of duplicating benchmark helpers.

**Risks / caveats**
- Relative-path coupling breaks if moved outside expected repo structure.
- `$(LIBZSTD)` marked `.PHONY`, so may rebuild library more often than needed.
- `clean` recurses into `lib clean`, potentially broader than contrib-only cleanup.

**Study notes**
- Useful reference for how contrib tools consume internal zstd components and compile with strict warning hygiene.
- Shows intended static-linking workflow for sequence-focused experiments.

---

## `sources/base-system/zstd/contrib/seqBench/seqBench.c`

**Purpose**
Minimal test/bench driver for zstd sequence APIs: generate sequences from input, compress from explicit sequences, decompress, and verify round-trip correctness.

**Important symbols / configuration**
- `#define ZSTD_STATIC_LINKING_ONLY`: enables advanced/internal API declarations in `zstd.h`.
- Core API usage:
  - `ZSTD_createCCtx()`
  - `ZSTD_sequenceBound(inBufSize)`
  - `ZSTD_generateSequences(...)`
  - `ZSTD_CCtx_setParameter(..., ZSTD_c_blockDelimiters, ZSTD_sf_explicitBlockDelimiters)`
  - `ZSTD_compressSequences(...)`
  - `ZSTD_decompress(...)`
- CLI contract: exactly one argument (`<file>`).

**Dependencies**
- zstd library headers/API (`zstd.h`) and linked static lib from Makefile.
- C stdlib/io/string facilities (`stdio.h`, `stdlib.h`, `string.h`, `assert.h` though `assert` is unused).

**Integration role**
- Contrib-side validation harness for sequence-level compression behavior.
- Demonstrates usage of explicit block delimiters with generated sequences.

**Risks / caveats**
- Missing error checks for `ZSTD_createCCtx`, `fopen`, `fseek/ftell`, `malloc`, `fread`, `ZSTD_generateSequences`, `ZSTD_decompress`.
- Potential type/size issues:
  - `long inBufSize` used with loops/indexing as `int`.
  - `seqsSize` treated as count from `ZSTD_sequenceBound`; correctness depends on API contract.
- Memory/resource leaks: no frees and no context destruction before exit.
- Error reporting prints raw `size_t` code, not `ZSTD_getErrorName`.
- `outBuf` allocated with `ZSTD_compressBound(inBufSize)` but `ZSTD_compressSequences` called with destination capacity `inBufSize` (tighter than allocation), reducing safety margin.

**Study notes**
- Good for understanding sequence API call order and required data flow (`input -> sequences -> compressed output -> decompression check`).
- Should be treated as experimental/sample code, not production-grade robustness baseline.

