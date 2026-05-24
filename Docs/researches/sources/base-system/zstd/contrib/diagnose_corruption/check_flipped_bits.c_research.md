# Research: sources/base-system/zstd/contrib/diagnose_corruption/check_flipped_bits.c

Source group: `group-009558-a4f30c50101a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/contrib/diagnose_corruption/.gitignore`
- **Purpose**: Ignores the generated diagnostic binary `check_flipped_bits` so local builds do not pollute version control.
- **Important config/symbols**: Single ignore entry: `check_flipped_bits`.
- **Dependencies/integration**: Matches the Makefile output target name exactly.
- **Risks**: If output name changes (e.g., with platform suffixes), ignore rule may become incomplete.
- **Study notes**: This file signals the directory is intended for local tool compilation/execution, not shipping binaries.

### `sources/base-system/zstd/contrib/diagnose_corruption/Makefile`
- **Purpose**: Builds the `check_flipped_bits` utility and ensures `../../lib/libzstd.a` is available first.
- **Important config/symbols**:
  - `ZSTDLIBDIR ?= ../../lib` (overrideable path to zstd library sources/artifacts).
  - `CFLAGS` includes zstd internal headers (`common`, `compress`, `decompress`) and strict warnings.
  - Target chain: `all -> check_flipped_bits`, and `check_flipped_bits` depends on `$(ZSTDLIBDIR)/libzstd.a`.
- **Dependencies**:
  - Requires C toolchain (`CC`, `make`) and zstd static library build support in `../../lib`.
  - Links statically against `libzstd.a`.
- **Integration role**: Contrib-side diagnostic tool build logic, isolated from main library build but reusing zstd build outputs.
- **Risks**:
  - Strict warning flags may fail on stricter/newer compilers if code diverges.
  - `clean` only removes `check_flipped_bits` (no extension handling except build-time `$(EXT)`).
- **Study notes**: Good example of “tool layered on top of in-tree static lib” with override hooks (`DEBUGFLAGS`, `MOREFLAGS`, `CPPFLAGS`, `LDFLAGS`).

### `sources/base-system/zstd/contrib/diagnose_corruption/check_flipped_bits.c`
- **Purpose**: Brute-force corruption diagnosis tool for a zstd frame: tries bit flips and full-byte substitutions to find mutations that turn a failing blob into a successfully decompressible one, and classifies failure modes by zstd error code.
- **Important symbols/configuration**:
  - `stuff_t`: central runtime state (input, perturbed buffer, output buffer, dict metadata/cache, `ZSTD_DCtx`, success/error counters).
  - `init_stuff()`: loads input, optional dictionary (`-d file`) or dictionary directory (`-D dir`, expects `DICTID.zstd-dict` naming), initializes decompression context.
  - `test_decompress()`: attempts stream decompression of current mutated buffer; handles dynamic dictionary swap when perturbed frame requests a different dict ID.
  - `perturb_bits()` and `perturb_bytes()`: exhaustive mutation loops (`8 * N` then `256 * N` attempts).
  - `print_summary()`: reports success count and per-error-code counts using `ZSTD_getErrorString`.
  - Uses advanced API with `#define ZSTD_STATIC_LINKING_ONLY`, `zstd.h`, `zstd_errors.h`.
- **Dependencies**:
  - zstd advanced decompression APIs (`ZSTD_DCtx`, `ZSTD_DDict`, `ZSTD_decompressStream`, dict ID helpers).
  - POSIX-ish file/stat/error behavior (`stat`, `%m`, `unistd.h`).
- **Integration role**: Offline forensic/debugging helper under `contrib`, not production decompression path; useful for investigating near-valid corrupted frames and dictionary mismatch behavior.
- **Risks/limitations**:
  - **Complexity**: very expensive on large inputs (`O(N*8 + N*256)` decompressions).
  - **Memory management**: `free_stuff()` does not free `perturbed` (leak); several early-return error paths in init/read helpers can leak partially allocated resources.
  - **Portability**: opens files with `"r"` (not binary mode), and uses `%m` in `fprintf` (GNU extension).
  - **Behavioral caveat**: success only means decompressor accepted mutated stream; does not validate semantic correctness of output.
- **Study notes**:
  - Useful pattern: classify corruption outcomes by zstd internal error code distribution.
  - Dictionary directory mode plus frame-extracted dict IDs is key for real-world corpora with multiple dicts.
  - `ZSTD_reset_session_only` reuse of one `DCtx` keeps repeated trials cheaper than recreating context each attempt.

