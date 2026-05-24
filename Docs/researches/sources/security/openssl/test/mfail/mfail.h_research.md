# Research: sources/security/openssl/test/mfail/mfail.h

Source group: `group-027116-ba96dc523f75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/mfail/mfail.c`

- **Purpose**
  - Implements a test-only memory-failure injection harness by installing OpenSSL global memory hooks (`CRYPTO_set_mem_functions`) and selectively failing `malloc`/`realloc` calls at controlled allocation indices.
  - Supports iterative test execution patterns: first count allocations, then rerun with injected failures (single, exhaustive, or sampled points).

- **Important symbols / configuration**
  - Global state: static `mf` struct (installation status, env-driven options, phase/mode tracking, counters, trigger flags).
  - Env parsing helpers: `env_is_true()`, `env_int()`.
  - Hooked allocators: `mf_malloc`, `mf_realloc`, `mf_free`; failure decision via `should_fail()`.
  - Installation: `mfail_install(optional)` reads env vars:
    - `OPENSSL_TEST_MFAIL_DISABLE`
    - `OPENSSL_TEST_MFAIL_SKIP_ALL`
    - `OPENSSL_TEST_MFAIL_SKIP_SLOW`
    - `OPENSSL_TEST_MFAIL_POINT`
    - `OPENSSL_TEST_MFAIL_START`
    - `OPENSSL_TEST_MFAIL_COUNT`
    - `OPENSSL_TEST_MFAIL_SLOW`
    - `OPENSSL_TEST_MFAIL_BACKTRACE`
  - Iteration/state machine:
    - `mfail_init(seq, flags)` chooses mode and resets state.
    - `mfail_has_next()` advances phases (`COUNTING` -> `INJECTING` -> `DONE`) and sets `fail_after`.
    - `compute_point()` spreads sampled points over `[start_point, total)`, rotated by `seq`.
  - Block control: `mfail_start()`/`mfail_end()` enable/disable counting window.
  - Manual controls: `mfail_arm_once(point)`, `mfail_disarm()`.
  - Diagnostics: optional backtrace printing via ASan (`__sanitizer_print_stack_trace`) or glibc/apple `execinfo`.

- **Dependencies**
  - Standard C: `stdio.h`, `stdlib.h`, `string.h`.
  - OpenSSL core API: `openssl/crypto.h` for memory hook install.
  - Platform/toolchain conditional dependencies:
    - ASan feature macros (`__has_feature(address_sanitizer)`, `__SANITIZE_ADDRESS__`).
    - `execinfo.h` for non-ASan backtrace on glibc/Apple.

- **Integration role**
  - Provides the runtime engine behind mfail testing: tests initialize once, iterate with `mfail_has_next()`, wrap target code with `mfail_start()/mfail_end()`, and assert behavior when allocation failures are injected.
  - `optional` install mode avoids hook setup when no mfail env configuration is active.

- **Risks / caveats**
  - Uses **global mutable state** and OpenSSL global memory hooks; likely not thread-safe and can interfere with other tests if lifecycle is not isolated.
  - `atoi`-based env parsing accepts malformed numeric strings loosely (no validation/error reporting).
  - Failure index logic depends on exact allocation ordering; small code changes can shift points and alter reproducibility.
  - Sampled-point math (`compute_point`) may produce clustered/duplicate practical coverage in small ranges.
  - `mfail_get_count()` returns current `alloc_count` (context-dependent), while `mfail_get_total()` is the preserved counting-pass total; callers must distinguish them.

- **Study notes**
  - Understand intended control loop: call `mfail_init` once per test case family, then repeatedly `mfail_has_next()` and execute workload.
  - Key reproducibility knobs are `seq`, `start_point`, `env_count`, and mode selection (`single` vs counted sampled/exhaustive).
  - Backtrace output is tied to the injection point, useful for mapping allocation index to call path.

## `sources/security/openssl/test/mfail/mfail.h`

- **Purpose**
  - Public interface for the mfail test helper, exposing mode/phase constants and lifecycle/query APIs used by tests.

- **Important symbols / configuration**
  - Flags:
    - `MFAIL_FLAG_COUNT` for enabling counted/sampled behavior.
  - Modes:
    - `MFAIL_MODE_EXHAUSTIVE`, `MFAIL_MODE_SAMPLED`, `MFAIL_MODE_SINGLE`.
  - Phases:
    - `MFAIL_PHASE_DONE`, `MFAIL_PHASE_COUNTING`, `MFAIL_PHASE_INJECTING`.
  - API groups:
    - Install/status: `mfail_install`, `mfail_is_installed`.
    - Execution loop: `mfail_init`, `mfail_has_next`, `mfail_start`, `mfail_end`.
    - Observability: `mfail_was_triggered`, `mfail_was_slow_skipped`, `mfail_get_count`, `mfail_get_total`, `mfail_iterations`, `mfail_get_point`, `mfail_get_phase`, `mfail_get_mode`, `mfail_get_slow_threshold`.
    - Low-level overrides: `mfail_arm_once`, `mfail_disarm`.
    - Env-driven skip queries: `mfail_env_skip_all`, `mfail_env_skip_slow`.

- **Dependencies**
  - Header-only dependency footprint is minimal; implementation requires OpenSSL and platform-specific debug/backtrace facilities.

- **Integration role**
  - Defines the contract test code relies on; separates policy/control (tests) from injection mechanics (`mfail.c`).

- **Risks / caveats**
  - API does not expose explicit reset beyond `mfail_init`; callers must follow lifecycle strictly.
  - Names imply test-only usage; using in non-test contexts could globally alter allocator behavior.

- **Study notes**
  - Treat as a small state-machine API: install once, init per run, iterate via `mfail_has_next`, bracket code under test with start/end, inspect trigger/phase/mode after each run.

