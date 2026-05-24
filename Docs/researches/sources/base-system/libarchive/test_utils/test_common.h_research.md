# Research: sources/base-system/libarchive/test_utils/test_common.h

Source group: `group-003681-3981b7af3b07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/test_utils/test_common.h`
- Purpose: Central test-harness header for libarchive tests; normalizes platform/compiler differences and exposes assertion/util APIs used by `test_*.c`.
- Important symbols/configuration: `DEFINE_TEST` macro rewrite; large assertion macro surface (`assertEqualInt`, `assertFileMode`, `assertMakeSymlink`, etc.); `PROGRAM` switch for program-vs-library harness; config selection chain (`config.h`, `config_freebsd.h`, `config_netbsd.h`, `config_windows.h`); printf-format attributes via `__LA_PRINTFLIKE`.
- Dependencies: System headers (`stat`, dir/ACL/xattr/time/process APIs), `archive_platform_acl.h`, `archive_platform_xattr.h`, optional `archive.h`/`archive_entry.h`, and `test_utils.h`.
- Integration role: Public contract between tests and harness implementation (`test_main.c` + utility modules). Most tests include this indirectly and rely on macro wrappers for standardized failure reporting with file/line context.
- Risks: Very macro-heavy API can hide control flow and side effects; many `#if` branches can drift across platforms; behavior depends strongly on compile-time feature macros.
- Study notes: Treat this as the harness “ABI” for tests. When adding checks, prefer new assertion helpers here instead of ad hoc per-test logic.

### `sources/base-system/libarchive/test_utils/test_main.c`
- Purpose: Core test runtime plus most assertion implementations, platform abstractions, capability probes, ref-file extraction, and test discovery/execution (`list.h`-driven).
- Important symbols/configuration: Global runtime flags (`verbosity`, `dump_on_failure`, `keep_temp_files`, `until_failure`, `fail_if_tests_skipped`), counters (`failures`, `skips`, `assertions`), test table (`tests[]`), temp/refdir resolution, `PROGRAM` mode (`testprogfile`, `testprog`, `assertVersion`), locale forcing via `set_c_locale`.
- Dependencies: `test.h` and generated `list.h`; OS APIs (POSIX/Windows file/process/time/ioctl); ACL/xattr backends; optional `posix_spawn`; libarchive entry ACL APIs in non-`PROGRAM` builds.
- Integration role: This is the executable harness entrypoint (`main`) and assertion backend for macros declared in `test_common.h`; it orchestrates per-test sandbox dirs/logs and aggregates results.
- Risks:
  - High cross-platform complexity (`_WIN32`, BSD/Linux/Solaris/Haiku/AIX paths) increases maintenance and behavior skew risk.
  - `assertion_file_contains_no_invalid_strings()` returns `0` even on success in shown code path, which is inconsistent with other assertion helpers and can cause false failures if callers check return value.
  - Some fixed-size buffers (`8192`, `1024`) and manual parsing/globbing logic (`test_filter`) are simple but fragile for edge inputs.
  - Privilege-dropping path (`RUN_TEST_UNPRIV`) and filesystem-feature probing can fail nondeterministically across CI environments/filesystems.
- Study notes: Best read in blocks: (1) failure/reporting pipeline, (2) assertion implementations, (3) utilities (`systemf`, `slurpfile`, ref extraction), (4) test scheduler/CLI. The assertion count/failure pipeline is the key invariant to preserve.

### `sources/base-system/libarchive/test_utils/test_utils.c`
- Purpose: Small shared helper implementations for data generation/checking used by tests.
- Important symbols/configuration: `fill_with_pseudorandom_data()` with optional `TEST_RANDOM_SEED`; internal `xorshift64`; fallback CRC helper `bitcrc32`; little-endian readers `i2le/i4le/i8le`.
- Dependencies: Standard C runtime (`stdlib`, `string`, `errno`, `assert`); no direct libarchive dependency.
- Integration role: Performance-oriented utility layer reused by tests needing deterministic/random-like payloads, CRC checks without zlib, and binary parsing helpers.
- Risks:
  - `fill_with_pseudorandom_data()` falls back to `rand()` seed, so outputs vary unless `TEST_RANDOM_SEED` is set (reproducibility risk).
  - `bitcrc32` is intentionally very slow; misuse in large hot paths can bloat test time.
- Study notes: For reproducible debugging/CI triage, set `TEST_RANDOM_SEED`. The unaligned-prefix/suffix pattern (`0xab`/`0xcd`) is useful when diagnosing alignment-sensitive behavior.

### `sources/base-system/libarchive/test_utils/test_utils.h`
- Purpose: Public declarations for shared test utilities in `test_utils.c`.
- Important symbols/configuration: Exposes `fill_with_pseudorandom_data`, `bitcrc32`, `i2le`, `i4le`, `i8le`; guarded by `TEST_UTILS_H`.
- Dependencies: `<stddef.h>`, `<stdint.h>`.
- Integration role: Lightweight include for tests/harness code that need deterministic data fill, CRC fallback, and little-endian integer decoding.
- Risks: Minimal; interface is small and stable, but return-width choices (`unsigned long` for CRC) are platform-dependent by C type size.
- Study notes: Keep this header narrow; any new utility should be broadly reusable across tests, not feature-specific to one test file.

