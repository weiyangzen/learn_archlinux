# Research: sources/base-system/zstd/contrib/seekable_format/tests/seekable_tests.c

Source group: `group-009577-45597c3a9fd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/contrib/seekable_format/tests/.gitignore`
- **Purpose:** Ignores locally generated test artifacts so they are not committed.
- **Important entries:** `seekable_tests` (built binary), `data.txt` (100MB generated input for stress test).
- **Dependencies/Integration role:** Matches outputs from `Makefile` targets `seekable_tests` and `data.txt`; keeps test workflow clean in this subdir.
- **Risks:** If artifact names change, stale/generated files may start showing up in git status.
- **Study notes:** Keep this file aligned with `clean` target and any new generated test files.

## `sources/base-system/zstd/contrib/seekable_format/tests/Makefile`
- **Purpose:** Builds and runs seekable-format tests plus a memory-bounded parallel compression regression check.
- **Important symbols/configuration:**
  - `ZSTDLIB_PATH`, `ZSTDLIB_NAME`, `ZSTDLIB`: static lib dependency (`../../../lib/libzstd.a`).
  - `CPPFLAGS`: includes seekable headers and zstd lib/common headers; sets `XXH_NAMESPACE=ZSTD_`.
  - `CFLAGS`: strict warning set with optimization + debug info.
  - `SEEKABLE_OBJS`: test source + seekable implementation objects + static lib.
  - Targets: `test`, `seekable_tests`, `parallel_compression_test`, `data.txt`, `clean`.
  - `parallel_compression_test` runs with `ulimit -Sv 102400` and `parallel_compression data.txt 1048576 2`.
- **Dependencies:** Requires prior/implicit buildability of `libzstd.a`, `contrib/seekable_format/examples/parallel_compression`, and `tests/datagen`.
- **Integration role:** Acts as local test entrypoint for seekable-format contrib code; validates both correctness (`seekable_tests`) and memory-sensitive path (`parallel_compression_test`).
- **Risks:**
  - `ulimit -Sv` behavior is shell/platform-dependent.
  - Hardcoded 100MB data generation can be slow/heavy in constrained environments.
  - Assumes relative directory layout remains unchanged.
- **Study notes:** Verify how this target is invoked in CI (if at all), and whether warning flags are consistent with top-level project test policies.

## `sources/base-system/zstd/contrib/seekable_format/tests/seekable_tests.c`
- **Purpose:** Unit/regression tests for `zstd_seekable` compression/decompression, seek table metadata, malformed input handling, and repeated random-access decompression behavior.
- **Important symbols/configuration:**
  - `buffWrapperWithTotal_t`, `readBuffWithTotal()`, `seekBuffWithTotal()`: custom `ZSTD_seekable_customFile` backend tracking total bytes read.
  - API coverage includes:
    - Compression path: `ZSTD_seekable_createCStream`, `..._initCStream`, `..._compressStream`, `..._endStream`.
    - Decompression/init path: `ZSTD_seekable_create`, `..._initBuff`, `..._initAdvanced`, `..._decompress`.
    - Seek table path: `ZSTD_seekTable_create_fromSeekable`, `getNumFrames`, frame offsets/sizes, `offsetToFrameIndex`.
  - Regression tests explicitly reference non-hang behavior for malformed data (issue comment `#2335` and another `#FIXME` placeholder).
- **Dependencies:** Standard C libs + `../zstd_seekable.h`; linked with seekable implementation and `libzstd.a` via Makefile.
- **Integration role:** Primary behavior contract for seekable format contrib module; checks correctness, error behavior, and some efficiency expectations (no unnecessary rereads on forward-only access).
- **Risks:**
  - Heavy use of `assert()` means some checks disappear in `NDEBUG` builds.
  - `goto _test_error` pattern is simple but can hide which exact assertion failed without extra logging.
  - Second malformed-input test still has `#FIXME` issue reference, reducing traceability.
  - Magic-number check uses bitwise `|` on boolean expressions; works here but is non-idiomatic and easy to misread.
- **Study notes:**
  - Good file to map expected `zstd_seekable` semantics (offset behavior, frame boundaries, error contracts).
  - Follow-up reading should include `zstd_seekable.h` and implementation files used in `SEEKABLE_OBJS` to correlate these tests with internal state/caching behavior.

