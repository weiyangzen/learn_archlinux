# Research: sources/base-system/zstd/contrib/recovery/recover_directory.c

Source group: `group-009574-7c8d72fc5bf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/contrib/recovery/Makefile`

**Purpose**
- Builds a small recovery utility `recover_directory` that splits concatenated `.zst` frames into separate files.

**Important symbols / configuration**
- `ZSTDLIBDIR ?= ../../lib`, `PROGRAMDIR ?= ../../programs`: overridable paths to zstd library and shared program helpers.
- `CFLAGS` includes strict warning set plus include paths for zstd headers and `util.h`.
- `FLAGS = $(CPPFLAGS) $(CFLAGS) $(LDFLAGS)`: compile+link flags funnel.
- Target `$(ZSTDLIBDIR)/libzstd.a`: invokes sub-make to build static zstd lib.
- Main build rule:
  - `recover_directory: recover_directory.c $(ZSTDLIBDIR)/libzstd.a $(PROGRAMDIR)/util.c`
  - Links source directly with `util.c` and static `libzstd.a`.
- `clean`: removes built binary.

**Dependencies**
- zstd static library (`libzstd.a`), `util.c/util.h` from `programs`, system C toolchain.

**Integration role**
- Sits in `contrib/recovery` as an opt-in utility; not core library build logic.
- Reuses internal zstd program helper code instead of duplicating file-size logic.

**Risks / caveats**
- Hardcoded relative paths can break if invoked from unexpected tree layouts.
- Aggressive warnings may fail on stricter/different compilers.
- Static-link expectation (`libzstd.a`) may mismatch environments preferring shared libs.

**Study notes**
- Check top-level zstd build conventions for `DEBUGFLAGS`, `MOREFLAGS`, `EXT`.
- Confirm whether this target is wired into any CI/jobs or intended as manual-only tool.

---

## FILE: `sources/base-system/zstd/contrib/recovery/recover_directory.c`

**Purpose**
- Reads a concatenated zstd file (multiple frames), then decompresses each frame into one output file named `PREFIX000...`.

**Important symbols / configuration**
- `#define ZSTD_STATIC_LINKING_ONLY`: enables advanced/internal zstd declarations needed by this tool.
- `CHECK(...)`: fail-fast macro with file/line diagnostics.
- `ZstdFrames`:
  - `data`, `size`: full input mapped in heap buffer.
  - `frames`: counted frame count.
  - `maxFrameSize`: largest compressed frame size found (currently computed but unused).
- Key functions:
  - `usage()`: CLI help.
  - `readFile()`: reads file, iterates with `ZSTD_findFrameCompressedSize()` to validate and count frames.
  - `computePadding()`: digits for zero-padded output index.
  - `main()`: argument checks, frame loop, per-frame `ZSTD_decompressStream()` to output file.

**Dependencies**
- zstd APIs: `ZSTD_findFrameCompressedSize`, `ZSTD_createDCtx`, `ZSTD_DCtx_reset`, `ZSTD_decompressStream`, error helpers.
- `util.h` (`UTIL_getFileSize`, `UTIL_FILESIZE_UNKNOWN`).
- libc stdio/stdlib/string.

**Integration role**
- Recovery helper for archives produced as concatenated frames (example in usage: recursive zstd output).
- Complements normal `zstd -d` by splitting frame-by-frame into separate files.

**Risks / caveats**
- Loads entire compressed file into RAM; large inputs may exhaust memory.
- `computePadding()` casts to `unsigned`; extreme frame counts could truncate.
- `snprintf` check uses `<= outFileNameSize`; truncation case (`ret == size`) is not rejected.
- Output files overwrite silently if names already exist.
- `maxFrameSize` is dead data (possible leftover/refactor gap).

**Study notes**
- Verify behavior with skippable frames and nonstandard frame concatenations.
- Compare this frame-walk logic with other zstd tools handling multi-frame streams.
- Consider whether streaming input (instead of full-file read) would be a safer future improvement.

