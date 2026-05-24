# Research: sources/base-system/zstd/contrib/seekable_format/examples/seekable_decompression_mem.c

Source group: `group-009576-67be05f6c62a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/contrib/seekable_format/examples/.gitignore`
- **Purpose:** Keeps locally built example binaries out of version control.
- **Important symbols/config:** Ignored targets: `seekable_compression`, `seekable_decompression`, `seekable_decompression_mem`, `parallel_processing`, `parallel_compression`.
- **Dependencies:** Coupled to executable names produced by the local `Makefile`.
- **Integration role:** Prevents noisy diffs during iterative C example builds.
- **Risks:** If binary names change in `Makefile`, ignore rules can drift and artifacts may be accidentally committed.
- **Study notes:** Quick check for expected demo outputs and naming conventions.

## `sources/base-system/zstd/contrib/seekable_format/examples/Makefile`
- **Purpose:** Builds seekable-format demo programs against `libzstd` and local seekable source files.
- **Important symbols/config:**
- `ZSTDLIB_PATH=../../../lib`, `ZSTDLIB_NAME=libzstd.a`, `ZSTDLIB_TARGET=libzstd.a-mt`.
- `CPPFLAGS` adds `XXH_NAMESPACE=ZSTD_` and includes for contrib/lib/common headers.
- `SEEKABLE_OBJS = ../zstdseek_compress.c ../zstdseek_decompress.c $(ZSTDLIB)`.
- Targets: `seekable_compression`, `seekable_decompression`, `seekable_decompression_mem`, `parallel_processing`, `parallel_compression`.
- `parallel_*` link with `-pthread`.
- **Dependencies:** Requires zstd library build system and seekable contrib C files.
- **Integration role:** Entry point for reproducible build of standalone examples used to exercise seekable APIs.
- **Risks:** `all` omits `parallel_compression` even though rule exists; may surprise users. Assumes static lib path/layout and multithread variant availability.
- **Study notes:** Good map of which demos are considered “core” (`all`) vs optional.

## `sources/base-system/zstd/contrib/seekable_format/examples/parallel_compression.c`
- **Purpose:** Demonstrates parallel frame-wise compression into seekable zstd format, preserving output frame order.
- **Important symbols/config:**
- `struct state`: shared output state (`fout`, mutex, `nextID`, pending job list, `ZSTD_frameLog`, compression level).
- `struct job`: per-frame task (`id`, buffers, sizes, checksum).
- `POOL_*` API for worker scheduling; `compressFrame()` does `XXH64` + `ZSTD_compress`.
- Ordered flush path: `addPending_inmutex()` + `flushPending_inmutex()` + `flushFrame()`.
- Seek table emission via `ZSTD_seekable_writeSeekTable()`.
- CLI: `FILE FRAME_SIZE NB_THREADS`; fixed compression level `5` in `main`.
- **Dependencies:** `zstd.h`, `zstd_errors.h`, `xxhash.h`, zstd threading (`threading.h`, `pool.h`), `../zstd_seekable.h`.
- **Integration role:** Shows how to build seekable archives with external parallelization while maintaining deterministic frame ordering and frame metadata logging.
- **Risks:** No validation of `atoi` inputs (`frameSize`, threads); potential zero/invalid values. Opens file separately for stdin/stdout path but output filename allocation for regular files is never freed (minor leak in short-lived tool). Uses per-job full `compressBound(frameSize)` allocation, potentially high memory usage.
- **Study notes:** Key pattern is decoupling compute order from write order with a mutex-protected pending list keyed by frame id.

## `sources/base-system/zstd/contrib/seekable_format/examples/parallel_processing.c`
- **Purpose:** Demo of parallel random-access processing: decompress each seekable frame independently and sum bytes.
- **Important symbols/config:**
- `struct sum_job { fname, sum, frameNb }`.
- `sumFrame()` opens file, initializes seekable reader, decompresses one frame (`ZSTD_seekable_decompressFrame`), computes byte sum.
- `sumFile_orDie()` gets frame count (`ZSTD_seekable_getNumFrames`), dispatches one job per frame, then reduces totals.
- CLI: `FILE NB_THREADS`.
- **Dependencies:** `pool.h`, `../zstd_seekable.h`, zstd core/error headers.
- **Integration role:** Illustrates embarrassingly parallel analytics workflow enabled by seekable frame boundaries.
- **Risks:** Each job reopens file and reinitializes seekable context (high overhead for many frames). No guard on `nbThreads<=0`. Unused helpers/macros (`realloc_orDie`, `fseek_orDie`, `MIN`, `fwrite_orDie`) suggest copy-paste residue.
- **Study notes:** Conceptually useful for per-frame map/reduce designs; not optimized for production I/O efficiency.

## `sources/base-system/zstd/contrib/seekable_format/examples/seekable_compression.c`
- **Purpose:** Serial streaming compression example producing `.zst` with seek table support.
- **Important symbols/config:**
- Creates `ZSTD_seekable_CStream`; init via `ZSTD_seekable_initCStream(cLevel, checksumFlag=1, frameSize)`.
- Streaming loop uses `ZSTD_seekable_compressStream`; finalize via `ZSTD_seekable_endStream`.
- `createOutFilename_orDie()` appends `.zst`.
- CLI: `FILE FRAME_SIZE [LEVEL]`, default level `5`.
- **Dependencies:** zstd stream sizing helpers (`ZSTD_CStreamInSize/OutSize`) and `../zstd_seekable.h`.
- **Integration role:** Baseline example for generating seekable archives from a single input stream.
- **Risks:** `atoi` parsing without validation; no explicit frame-size sanity checks. Uses stdout-style `printf` for usage/errors inconsistently vs stderr in other files.
- **Study notes:** Demonstrates the official seekable CStream lifecycle and recommended in/out buffer sizing pattern.

## `sources/base-system/zstd/contrib/seekable_format/examples/seekable_decompression.c`
- **Purpose:** Random-access decompression of a byte range from a seekable `.zst` file to stdout.
- **Important symbols/config:**
- Initializes reader with `ZSTD_seekable_initFile`.
- Loop calls `ZSTD_seekable_decompress(seekable, outBuf, chunk, startOffset)` until `startOffset >= endOffset` or result `0`.
- CLI: `FILE START END`.
- **Dependencies:** zstd errors + `../zstd_seekable.h`.
- **Integration role:** Read-side counterpart to seekable compressor, demonstrating offset-based extraction.
- **Risks:** Closes `stdout` via `fclose_orDie(fout)`; acceptable in short tool, but atypical. No validation that `START<=END` or offsets are nonnegative/in-range.
- **Study notes:** Core API to remember is offset-driven `ZSTD_seekable_decompress`, not frame-number APIs.

## `sources/base-system/zstd/contrib/seekable_format/examples/seekable_decompression_mem.c`
- **Purpose:** Same range-decompression demo as file-based variant, but initializes seekable reader from an in-memory compressed buffer.
- **Important symbols/config:**
- Hard cap `MAX_FILE_SIZE (8 * 1024 * 1024)`.
- Reads entire file into `buffIn`, then `ZSTD_seekable_initBuff(seekable, buffIn, inSize)`.
- Reuses offset-loop with `ZSTD_seekable_decompress`.
- CLI: `FILE START END`.
- **Dependencies:** `zstd_seekable.h` (local include path differs from sibling file), zstd headers.
- **Integration role:** Demonstrates in-memory initialization path for environments with preloaded blobs.
- **Risks:** Silent truncation risk for files larger than `MAX_FILE_SIZE` (only first 8 MiB read). Same offset validation and stdout-close concerns as file variant. Include path inconsistency (`"zstd_seekable.h"` vs `"../zstd_seekable.h"`) depends on build include flags.
- **Study notes:** Useful to compare with file-based init to understand `initFile` vs `initBuff` tradeoffs (memory footprint vs I/O calls).

