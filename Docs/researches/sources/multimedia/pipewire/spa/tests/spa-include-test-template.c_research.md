# Research: sources/multimedia/pipewire/spa/tests/spa-include-test-template.c

Source group: `group-025606-9f624229ae05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/tests/benchmark-aec.c`
- **Purpose**: Offline benchmark/harness for SPA AEC (`SPA_TYPE_INTERFACE_AUDIO_AEC`) using recorded mic (`rec`) and playback (`play`) WAV-like streams, writing processed output.
- **Important symbols/config**:
  - `struct data`: runtime state for plugin dir, support interfaces, AEC handle, block size.
  - `load_handle()`: dynamic SPA factory loader via `dlopen` + `dlsym`.
  - `init()`: builds support table (`System`, `Loop`, `Log`, etc.) and loads default WebRTC AEC plugin.
  - `spa_dict_from_json()`: parses optional JSON arg blob into `spa_dict` for AEC init.
  - `spa_audio_aec_init2()` / `spa_audio_aec_run()`: core AEC lifecycle.
  - `SPA_PLUGIN_DIR` and `SPA_DEBUG` env vars affect plugin resolution/log level.
- **Dependencies**: SPA support/plugin/audio-aec APIs, `libdl`, `libsndfile`, libc.
- **Integration role**: Test/benchmark executable used by SPA test suite to validate plugin loading + real data-path behavior with file-based inputs.
- **Risks / caveats**:
  - Potential mapping mistakes in `format_info` (`alaw` uses `SF_FORMAT_ULAW`; `f64` maps to `SPA_AUDIO_FORMAT_F32`).
  - `spa_dict_from_json()` uses `if (i > n_items)` (likely off-by-one; should guard `>=`).
  - Parsed JSON key/value allocations are never freed.
  - Large VLAs (`channels * aec_samples`) can pressure stack.
  - Hard failure path uses `exit(255)` in helpers (not library-friendly behavior).
- **Study notes**: Good reference for minimal SPA plugin bootstrapping and channel deinterleave/interleave flow expected by `spa_audio_aec_run()`.

### `sources/multimedia/pipewire/spa/tests/benchmark-dict.c`
- **Purpose**: Microbenchmark for `spa_dict_lookup()` before/after `spa_dict_qsort()` to estimate query throughput impact.
- **Important symbols/config**:
  - `MAX_COUNT` (lookup iterations), `MAX_ITEMS` (dictionary item pool).
  - `gen_values()`, `gen_dict()`, `test_query()`, `test_lookup()`.
  - Uses `CLOCK_MONOTONIC` + `SPA_TIMESPEC_TO_NSEC`.
- **Dependencies**: SPA dict/string utils, libc (`random`, `clock_gettime`, `assert`).
- **Integration role**: Performance regression probe for dictionary lookup behavior with unsorted vs sorted dicts.
- **Risks / caveats**:
  - No RNG seeding (`srandom`) means deterministic sequence across runs.
  - Timing/speedup reporting appears inconsistent: `t3` assigned twice and speedup denominator uses `(t4 - t2)` instead of parse interval `(t4 - t3)`.
  - Static global buffers make it single-thread/non-reentrant.
- **Study notes**: Demonstrates expected optimization path: call `spa_dict_qsort()` once when many lookups follow.

### `sources/multimedia/pipewire/spa/tests/benchmark-pod.c`
- **Purpose**: Benchmark SPA POD construction/parsing APIs for media format objects.
- **Important symbols/config**:
  - `test_builder()`: low-level push/pop builder API.
  - `test_builder2()`: macro-heavy `spa_pod_builder_add_object()` variant.
  - `test_parse()`: manual object property iteration (`SPA_POD_OBJECT_FOREACH`).
  - `test_parser()`: declarative parse (`spa_pod_parse_object`).
  - 1-second timed loop per test with `MAX_COUNT` ceiling.
- **Dependencies**: SPA POD builder/parser APIs, format/video param helpers, libc timing/assert.
- **Integration role**: Internal performance comparison of alternate SPA POD encode/decode styles.
- **Risks / caveats**:
  - Per-iteration `clock_gettime()` overhead is included in benchmark loop.
  - Stack-local fixed buffer (`1024`) assumes object fits; no overflow handling shown.
  - Microbenchmark reflects synthetic hot-loop behavior, not full pipeline costs.
- **Study notes**: Useful side-by-side example of equivalent format-object handling with different SPA POD APIs.

### `sources/multimedia/pipewire/spa/tests/meson.build`
- **Purpose**: Build/test wiring for SPA test binaries and header-include compile checks.
- **Important symbols/config**:
  - Optional `find` program used to enumerate all SPA headers (excluding `type-info.h`), generate per-header compile smoke tests.
  - `benchmark_apps` list defines benchmark executables.
  - Conditionally adds `benchmark-aec` when `sndfile_dep` is available.
  - Benchmarks run with `SPA_PLUGIN_DIR` env set from `spa_dep.get_variable('plugindir')`.
- **Dependencies**: Meson, `spa_dep`, `dl_lib`, `pthread_lib`, `mathlib`, optional `sndfile_dep`.
- **Integration role**: Ensures SPA headers are individually includable and benchmark targets are built/executable in CI/installed tests.
- **Risks / caveats**:
  - Header smoke tests depend on host `find` supporting GNU-style `-printf`.
  - Excluding `type-info.h` leaves known circular-include area untested.
- **Study notes**: Good pattern for auto-generated include-coverage tests plus conditional benchmark registration.

### `sources/multimedia/pipewire/spa/tests/spa-include-test-template.c`
- **Purpose**: Template source used by Meson to generate one compile test per SPA header.
- **Important symbols/config**: `#include <@INCLUDE@>` token replaced via `configure_file`.
- **Dependencies**: Header under test + toolchain.
- **Integration role**: Compile-only sanity check for standalone includability of SPA public headers.
- **Risks / caveats**: Only verifies compilation, not runtime/API semantics.
- **Study notes**: Minimal template intentionally avoids extra includes to catch hidden header dependency issues.

### `sources/multimedia/pipewire/spa/tests/stress-ringbuffer.c`
- **Purpose**: Two-thread stress test validating SPA ringbuffer correctness under sustained producer/consumer wraparound.
- **Important symbols/config**:
  - `DEFAULT_SIZE`, `ARRAY_SIZE`, `MAX_VALUE`.
  - Shared `spa_ringbuffer rb`, backing `data`, and completion semaphore `sem`.
  - `writer_start()` writes incrementing int pattern; `reader_start()` checks exact sequence via `cmp_array()`.
  - Stop condition near `INT32_MAX` index rollover boundary.
- **Dependencies**: SPA ringbuffer API, pthreads, semaphores, scheduler APIs.
- **Integration role**: Concurrency/correctness stress coverage for lock-free ringbuffer read/write/index update primitives.
- **Risks / caveats**:
  - Busy-spin loops can consume full CPU.
  - No `pthread_join`; completion inferred by two `sem_timedwait` calls.
  - Timeout/error paths from `sem_timedwait` beyond `EINTR` are not handled explicitly.
  - `malloc(size)` result not checked; memory/semaphore not cleaned up on normal exit.
- **Study notes**: Practical example of expected read/write index usage (`get_*_index` + `*_update`) and wrap-safe modulo addressing.

