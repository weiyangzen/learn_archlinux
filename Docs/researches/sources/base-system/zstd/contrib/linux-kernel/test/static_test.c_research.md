# Research: sources/base-system/zstd/contrib/linux-kernel/test/static_test.c

Source group: `group-009565-88f2e6e57a27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/contrib/linux-kernel/test/Makefile`
- **Purpose**: Builds a Linux-kernel-flavored static zstd library (`liblinuxzstd.a`) plus two test binaries (`test`, `static_test`), then runs functional and macro-sanitization checks.
- **Important symbols/config**:
  - `LINUX`, `LINUX_ZSTDLIB`: bind test build to `../linux/lib/zstd`.
  - `CPPFLAGS`: includes kernel/zstd headers, `-DNDEBUG`, and `-DZSTD_ASAN_DONT_POISON_WORKSPACE`.
  - Source aggregation via `wildcard` across module/common/compress/decompress, including `.S` files.
  - `run-test` target executes `macro-test.sh`, `./test`, `./static_test`.
- **Dependencies**: C toolchain (`CC`, `AR`), Linux zstd sources/headers under `../linux`, shell script runtime.
- **Integration role**: Acts as the validation harness for the “freestanding Linux-kernel zstd” conversion output, ensuring it compiles/links as a static library and passes behavior checks.
- **Risks**:
  - `-DNDEBUG` can hide assertion-related failures in code paths.
  - `clean` uses `**` glob (`$(LINUX_ZSTDLIB)/**/*.o`), which may not expand in all `/bin/sh` environments.
  - Build assumes layout of `../linux` tree; fragile if directory structure changes.
- **Study notes**: Compare this harness with kernel in-tree zstd build flags to detect drift; verify whether ASAN workspace poisoning is intentionally disabled for all CI modes.

### `sources/base-system/zstd/contrib/linux-kernel/test/macro-test.sh`
- **Purpose**: Verifies that platform/config macros were fully removed from imported sources after `freestanding.py` processing.
- **Important symbols/config**:
  - `INCLUDE_DIR`, `LIB_DIR`: scan targets under `../linux/include` and `../linux/lib`.
  - `test_not_present <macro>`: recursive grep, fails if any match exists.
  - Checked macros include `ZSTD_NO_INTRINSICS`, `_MSC_VER`, `_WIN32`, `__linux__`, etc.
- **Dependencies**: POSIX `sh`, `grep`, expected Linux-source directory layout.
- **Integration role**: Guards portability cleanup; catches incomplete macro-elimination that could reintroduce non-freestanding/platform-specific code.
- **Risks**:
  - `grep -r $1` is unquoted and regex-based; potential false positives/interpretation issues.
  - Pure string absence check can miss semantically equivalent macro logic rewritten differently.
- **Study notes**: If failures appear, inspect freestanding transformation rules first; consider fixed-string grep (`-F`) and quoting for robustness.

### `sources/base-system/zstd/contrib/linux-kernel/test/static_test.c`
- **Purpose**: Minimal decompression smoke test using only static decompression-source inclusion path.
- **Important symbols/config**:
  - Includes `"decompress_sources.h"` and `<linux/zstd.h>`.
  - `kEmptyZstdFrame`: hardcoded valid empty zstd frame.
  - `test_decompress_unzstd()`: allocates `dctx` workspace via `zstd_dctx_workspace_bound()`, initializes with `zstd_init_dctx()`, decompresses empty frame and asserts output size `0`.
  - `CONTROL(...)`: abort-on-failure assertion macro.
- **Dependencies**: Linux zstd decompression API, libc allocation/IO.
- **Integration role**: Confirms basic decompressor initialization and frame handling in freestanding/static context without full stream test complexity.
- **Risks**:
  - Single test vector; limited coverage (no error-path or non-empty frame validation).
  - Heap allocation assumptions are unchecked beyond null checks.
- **Study notes**: Good entry point for understanding one-shot dctx APIs before studying stream-based tests in `test.c`.

### `sources/base-system/zstd/contrib/linux-kernel/test/test.c`
- **Purpose**: Main regression/behavior test suite for kernel zstd wrappers: compression/decompression streaming, single-shot APIs, level bounds, and approximate stack usage.
- **Important symbols/config**:
  - `test_data_t` + `create_test_data()`/`free_test_data()`: allocates 128 KiB input/output/compressed buffers.
  - `test_btrfs()`:
    - Iterates levels `-1..15`, derives params via `zstd_get_params`.
    - Uses workspace sized by max of cstream/dstream bounds.
    - Exercises chunked `zstd_compress_stream`/`zstd_end_stream` and `zstd_decompress_stream`.
    - Validates `windowLog <= 17`, round-trip equality.
  - `test_decompress_unzstd()`:
    - Compresses at level `19` via cctx API, then single-shot decompresses via dctx API.
  - `test_f2fs()`: checks level range (`zstd_min_clevel() < 0`, `zstd_max_clevel() == 22`).
  - Stack probe path (`set_stack`/`fill_stack`/`check_stack`): estimates max stack touched and enforces `<= 2560` bytes.
- **Dependencies**: `<linux/zstd.h>`, libc, compiler support for GNU attributes and inline asm.
- **Integration role**: Encodes filesystem-oriented expectations (btrfs/f2fs usage patterns and stack constraints) against the imported zstd kernel library.
- **Risks**:
  - Stack measurement technique is heuristic/compiler-sensitive; may vary with optimization/ABI.
  - Hardcoded max compression level (`22`) can break when upstream zstd changes.
  - Test data is all-zero input; may not expose edge behavior seen with high-entropy data.
- **Study notes**: This file is the best map of expected API usage contracts for kernel consumers; track any upstream API/constant changes here first when rebasing zstd.

