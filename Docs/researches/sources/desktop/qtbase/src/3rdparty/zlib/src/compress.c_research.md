# Research: sources/desktop/qtbase/src/3rdparty/zlib/src/compress.c

Source group: `group-014087-bbfe827a39e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/zlib/src/ChangeLog`
- **Purpose:** Historical record of zlib evolution plus Qt-specific fork note (`1.3.2 (Qt)` stripped copy + `qtpatches.diff`).
- **Important symbols/configuration:** Documents feature and API additions (`*_z` size_t variants, `deflateUsed()`, combine helpers), build knobs (`--undefined`, `--mandir`, `--memory`, CMake/Bazel), and platform toggles (`ZLIB_INSECURE`, ARM/s390x CRC paths).
- **Dependencies:** Mirrors cross-file behavior in `deflate.c`, `crc32.c`, `adler32.c`, `gz*`, `minizip`, and build scripts.
- **Integration role:** Primary provenance source to understand why Qt’s vendored copy diverges and which bug/security fixes are expected.
- **Risks:** Easy to miss behavior changes when upgrading Qt’s vendored zlib (e.g., stricter input checks, wrapper behavior, ABI-affecting additions).
- **Study notes:** Use as a migration checklist when rebasing Qt patches on newer upstream zlib.

## FILE: `sources/desktop/qtbase/src/3rdparty/zlib/src/README`
- **Purpose:** Top-level usage/build/license document for zlib 1.3.2, with explicit Qt-vendoring note.
- **Important symbols/configuration:** Build entry points (`./configure; make test; make install`), target-specific guidance (Win32/VMS), RFC references (1950/1951/1952), and compatibility notes.
- **Dependencies:** Refers users to `zlib.h`, `ChangeLog`, test programs, and platform makefiles.
- **Integration role:** Consumer-facing contract: where APIs are documented and what legal/redistribution expectations apply.
- **Risks:** If this README diverges from Qt patch behavior, downstream users may assume upstream semantics that don’t fully match.
- **Study notes:** Treat as policy/contract doc, not implementation truth; verify behavior in source for Qt-specific builds.

## FILE: `sources/desktop/qtbase/src/3rdparty/zlib/src/adler32.c`
- **Purpose:** Adler-32 checksum implementation and checksum-combine utilities.
- **Important symbols/configuration:** `BASE=65521`, `NMAX=5552`, unrolled macros (`DO1..DO16`), optional `NO_DIVIDE` reduction path, APIs `adler32_z`, `adler32`, `adler32_combine[_64]`.
- **Dependencies:** `zutil.h` types/macros (`uLong`, `z_size_t`, `z_off64_t`, `Z_NULL`).
- **Integration role:** Used by zlib wrapper integrity (`deflate` with wrap=1) and dictionary/header checksum flows.
- **Risks:** Incorrect `len2` handling in combine is guarded (negative returns `0xffffffffUL`), but callers must interpret that sentinel correctly.
- **Study notes:** `*_z` is the size_t-safe core; legacy APIs are thin wrappers.

## FILE: `sources/desktop/qtbase/src/3rdparty/zlib/src/compress.c`
- **Purpose:** In-memory convenience compression API on top of streaming deflate.
- **Important symbols/configuration:** `compress2_z`, `compress_z`, legacy wrappers, chunking with `uInt max=(uInt)-1`, and bound calculators `compressBound_z`/`compressBound`.
- **Dependencies:** `zlib.h`, `deflateInit/deflate/deflateEnd`.
- **Integration role:** Simplifies one-shot compression for callers not managing `z_stream` manually.
- **Risks:** Caller must pre-size output correctly; pointer/length validation is strict and returns `Z_STREAM_ERROR` for invalid NULL combinations.
- **Study notes:** For very large buffers, `_z` versions avoid truncation from `uLong`.

## FILE: `sources/desktop/qtbase/src/3rdparty/zlib/src/crc32.c`
- **Purpose:** CRC-32 computation engine with multiple optimized paths and CRC combination math.
- **Important symbols/configuration:** Polynomial `POLY`, braid params `N` and `W`, optional `DYNAMIC_CRC_TABLE`, ARM CRC instruction path (`ARMCRC32`), s390x hook (`HAVE_S390X_VX`), APIs `crc32_z`, `get_crc_table`, `crc32_combine*`.
- **Dependencies:** `zutil.h`, generated/static `crc32.h`, optional arch hook header (`contrib/crc32vx/...`).
- **Integration role:** Core checksum for gzip wrapper, gz* I/O validation, and stream-combine operations.
- **Risks:** Dynamic table init has threading caveats if not using the `z_once` path correctly; architecture-specific paths increase portability/test complexity.
- **Study notes:** Combination APIs (`*_combine_gen/op`) enable incremental/parallel CRC workflows without rehashing full data.

## FILE: `sources/desktop/qtbase/src/3rdparty/zlib/src/deflate.c`
- **Purpose:** Main DEFLATE compressor implementation (stored, fast, slow, RLE, Huffman-only modes) plus stream lifecycle APIs.
- **Important symbols/configuration:** `configuration_table` by level, hash/window macros (`INSERT_STRING`, `CLEAR_HASH`, `MAX_DIST`), state machine statuses, wrapper handling (`wrap` for raw/zlib/gzip), `deflateBound_z`, dictionary/header/pending/prime/tune APIs.
- **Dependencies:** `deflate.h`, `adler32`, `crc32`, trees helpers (`_tr_*`), allocator hooks from `z_stream`.
- **Integration role:** Central compressor backend used by `compress.c` and gz write paths; manages format framing and block emission.
- **Risks:** Very stateful code; subtle bugs can appear around flush transitions, sliding-window/hash consistency, and copy/reset paths (`deflateCopy`, `deflateParams` transitions).
- **Study notes:** Read with `deflate.h` and trees code together; many invariants are encoded in comments/macros rather than type system.

## FILE: `sources/desktop/qtbase/src/3rdparty/zlib/src/deflate.h`
- **Purpose:** Internal deflate data structures, constants, and internal function contracts.
- **Important symbols/configuration:** `deflate_state`, Huffman constants (`L_CODES`, `D_CODES`, `MAX_BITS`), mode states (`INIT_STATE`..`FINISH_STATE`), compile-time knobs (`NO_GZIP`, optional `LIT_MEM`), fast tally macros.
- **Dependencies:** `zutil.h`, internal trees functions, external arrays `_length_code` / `_dist_code`.
- **Integration role:** Shared ABI-internal contract between `deflate.c` and `trees.c`; not for external consumers.
- **Risks:** Any struct/layout change can break internal assumptions across files; macro-heavy tally paths are performance-critical and harder to audit.
- **Study notes:** Treat as compressor “schema”; map each field usage in `deflate.c` to understand lifecycle and invariants.

## FILE: `sources/desktop/qtbase/src/3rdparty/zlib/src/gzclose.c`
- **Purpose:** Minimal dispatcher for `gzclose()` to avoid unnecessary linkage of read/write paths.
- **Important symbols/configuration:** `NO_GZCOMPRESS` gate; routes to `gzclose_r` or `gzclose_w` based on `state->mode`.
- **Dependencies:** `gzguts.h`, gz read/write close implementations elsewhere.
- **Integration role:** Link-time size optimization and API entry point.
- **Risks:** Wrong mode integrity would route to wrong close path; mitigated by internal mode constants.
- **Study notes:** Small file but important for build-size behavior in partial-feature builds.

## FILE: `sources/desktop/qtbase/src/3rdparty/zlib/src/gzguts.h`
- **Purpose:** Internal header for gz* subsystem portability, config flags, and `gz_state` definition.
- **Important symbols/configuration:** Qt hook (`#include <qconfig.h>`, `QT_VISIBILITY_AVAILABLE` -> `HAVE_HIDDEN`), LFS macro handling (`_LARGEFILE64_SOURCE`, `_FILE_OFFSET_BITS`), platform toggles (`WIDECHAR`, `NO_GZCOMPRESS`), buffer defaults (`GZBUFSIZE`), mode constants, `gz_state` fields.
- **Dependencies:** `zlib.h`, libc headers, OS-specific headers (`io.h`, `fcntl.h`, etc.).
- **Integration role:** Shared contract for `gzlib.c`, `gzread.c`, `gzwrite.c`, `gzclose*.c`.
- **Risks:** Preprocessor complexity can cause platform-specific regressions; macro order (LFS/visibility) materially affects ABI and symbol exposure.
- **Study notes:** In Qt context, this file is a key fork-integration point because of `qconfig.h` visibility adaptation.

## FILE: `sources/desktop/qtbase/src/3rdparty/zlib/src/gzlib.c`
- **Purpose:** Common gz* file management logic: open, mode parsing, seek/tell/offset, rewind, error handling, and shared state reset.
- **Important symbols/configuration:** `gz_open`, `gz_reset`, `LSEEK` platform abstraction, mode flags (`r/w/a`, `T`, `G`, `N`, `e`, `x`, compression strategy chars), wide-char open support, deferred seek via `state->skip`.
- **Dependencies:** `gzguts.h`, OS syscalls (`open`, `fcntl`, `lseek` variants), allocator/string functions.
- **Integration role:** Core runtime scaffolding for higher-level gz read/write implementations.
- **Risks:** Complex mode semantics and platform branches (Windows, CE, LFS) are error-prone; incorrect direct/gzip mode handling can silently alter behavior.
- **Study notes:** Focus on `state->direct`, `state->how`, and `state->skip` interactions to understand transparent vs gzip and deferred seek behavior.

