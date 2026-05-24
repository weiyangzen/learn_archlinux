# Research: sources/base-system/coreutils/src/blake2/blake2b-ref.c

Source group: `group-001168-1d70e546f586`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/coreutils/src/blake2/.gitignore](/home/sansha/Github/learn_archlinux/sources/base-system/coreutils/src/blake2/.gitignore)
- Purpose: Ignores autotools/libtool build artifacts local to this directory (`/.dirstamp`, `/.deps`).
- Important config: Leading `/` anchors patterns to this directory root, so only local entries are ignored.
- Dependencies: Build system behavior (automake dependency tracking).
- Integration role: Keeps generated dependency metadata out of version control during coreutils/blake2 builds.
- Risks: Minimal; if build system changes artifact names, ignore list may become stale.
- Study notes: Cross-check with parent `.gitignore`/`Makefile.am` for other generated files.

## FILE: [sources/base-system/coreutils/src/blake2/b2sum.c](/home/sansha/Github/learn_archlinux/sources/base-system/coreutils/src/blake2/b2sum.c)
- Purpose: Provides stream hashing helper(s) for BLAKE2; currently active code is `blake2b_stream`.
- Important symbols/configuration:
  - Active: `int blake2b_stream(FILE *stream, void *resstream, size_t outbytes)`.
  - Disabled (`#if 0`): `blake2s_stream`, `blake2sp_stream`, `blake2bp_stream`, and a standalone `main`/CLI parser.
  - Buffer size for active path: `32768` bytes.
- Dependencies:
  - C runtime: `fread`, `ferror`, `feof`, `malloc/free`.
  - Crypto API: `blake2b_init/update/final` from `blake2.h`.
- Integration role: Acts as file-stream adapter between stdio input and the BLAKE2b core implementation used elsewhere in the project.
- Risks:
  - `blake2b_init` return value is not checked; invalid `outbytes` could propagate undefined state handling.
  - Uses heap allocation per call; failure returns `-1` cleanly, but may be avoidable with stack/static buffering.
  - Extensive disabled code may diverge from active coreutils behavior if someone re-enables it later.
- Study notes: Find current top-level `b2sum` command entrypoint in this repo to confirm how `blake2b_stream` is consumed and how `outbytes` is validated upstream.

## FILE: [sources/base-system/coreutils/src/blake2/b2sum.h](/home/sansha/Github/learn_archlinux/sources/base-system/coreutils/src/blake2/b2sum.h)
- Purpose: Small interface header for stream hashing and digest size constants.
- Important symbols/configuration:
  - `blake2b_stream(...)` prototype with `_GL_ATTRIBUTE_NONNULL((1))`.
  - `typedef int (*blake2fn)(FILE *, void *, size_t);`
  - `#define BLAKE2S_OUTBYTES 32`, `#define BLAKE2B_OUTBYTES 64`.
- Dependencies:
  - Requires `FILE`/`size_t` and gnulib attribute macros to be available via prior includes.
- Integration role: Shared declaration point for modules selecting hash-stream function pointers.
- Risks:
  - Constant duplication with `blake2.h` enums can drift.
  - Header is not self-contained (missing direct includes for `FILE`, `size_t`, attribute macro definitions).
- Study notes: Check include order in consumers; consider deduplicating constants via `blake2.h`.

## FILE: [sources/base-system/coreutils/src/blake2/blake2-impl.h](/home/sansha/Github/learn_archlinux/sources/base-system/coreutils/src/blake2/blake2-impl.h)
- Purpose: Low-level portability helpers for endian load/store, rotation, and secure memory zeroing.
- Important symbols/configuration:
  - Endian detection via `<endian.h>` and `BYTE_ORDER`.
  - `load16/32/48/64`, `store16/32/48/64`.
  - `rotr32`, `rotr64`.
  - `secure_zero_memory` with volatile function pointer to prevent memset optimization-out.
- Dependencies:
  - System headers: `<endian.h>`, `<stdint.h>`, `<string.h>`.
  - Compiler feature checks for `inline` behavior.
- Integration role: Shared internal primitives used by reference implementations (`blake2b-ref.c`, likely others).
- Risks:
  - `<endian.h>` portability varies by platform/toolchain.
  - Rotation helpers assume non-zero/non-width shift counts at call sites (UB if misused).
- Study notes: Verify all call sites pass safe rotation constants and confirm portability shims for non-glibc environments.

## FILE: [sources/base-system/coreutils/src/blake2/blake2.h](/home/sansha/Github/learn_archlinux/sources/base-system/coreutils/src/blake2/blake2.h)
- Purpose: Public API/ABI definition for BLAKE2 variants (s, b, sp, bp, xs, xb), including state and parameter structs.
- Important symbols/configuration:
  - Constants: block/output/key/salt/personal sizes for BLAKE2s/BLAKE2b.
  - State structs: `blake2s_state`, `blake2b_state`, parallel/XOF states.
  - Packed parameter structs via `BLAKE2_PACKED(...)`.
  - Compile-time size assertions (`BLAKE2_DUMMY_1/2`) to enforce exact param struct sizes.
  - Streaming, variable-output, and one-shot API prototypes.
- Dependencies:
  - `<stddef.h>`, `<stdint.h>`.
  - `_GL_ATTRIBUTE_PACKED` and `_GL_ATTRIBUTE_NONNULL` (gnulib/config-provided macros).
- Integration role: Core contract between all BLAKE2 implementation files and upper-level callers like stream wrappers/tools.
- Risks:
  - ABI/layout sensitivity: packing macros and compiler behavior must remain consistent.
  - Non-self-contained with gnulib attribute macros unless include chain guarantees them.
- Study notes: Confirm where `_GL_ATTRIBUTE_*` is defined in this repo and whether external consumers include this header safely.

## FILE: [sources/base-system/coreutils/src/blake2/blake2b-ref.c](/home/sansha/Github/learn_archlinux/sources/base-system/coreutils/src/blake2/blake2b-ref.c)
- Purpose: Reference C implementation of BLAKE2b (init, keyed init, update, final, one-shot alias).
- Important symbols/configuration:
  - Constants: `blake2b_IV`, `blake2b_sigma`.
  - Core internals: `blake2b_compress`, macros `G` and `ROUND`.
  - State control: `blake2b_set_lastblock`, `blake2b_increment_counter`, `blake2b_init_param`.
  - Public APIs: `blake2b_init`, `blake2b_init_key`, `blake2b_update`, `blake2b_final`, `blake2b`, `blake2` alias.
  - Conditional code: `SUPERCOP` adapter and `BLAKE2B_SELFTEST` KAT-based test main.
- Dependencies:
  - `blake2.h` for types/constants/API.
  - `blake2-impl.h` for load/store/rotate/secure zero.
  - `blake2-kat.h` only when selftest macro is enabled.
- Integration role: Cryptographic engine underlying stream adapters and any higher-level checksum tool usage.
- Risks:
  - `blake2b()` ignores return from `blake2b_final` and returns `0` unconditionally after prior checks; low practical risk but weak error propagation.
  - `blake2b_init_param` does not validate null pointers (caller discipline required).
  - Macro-based compression is performance-oriented but harder to audit/modify safely.
- Study notes: Good next checkpoint is cross-reading `blake2s`/parallel variants for consistency in validation and error propagation patterns.

