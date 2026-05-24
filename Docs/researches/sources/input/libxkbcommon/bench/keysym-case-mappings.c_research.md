# Research: sources/input/libxkbcommon/bench/keysym-case-mappings.c

Source group: `group-022718-954f8c6ce607`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libxkbcommon/bench/atom.c`
- **Purpose:** Micro-benchmark for atom table intern/lookup throughput using a real-word corpus (`/usr/share/dict/words`).
- **Important symbols/config:** `BENCHMARK_ITERATIONS=100`; `atom_table_new/free`, `atom_intern`, `atom_text`; `darray(char *)` storage for loaded words.
- **Dependencies:** Internal bench utility (`bench.h`), atom API (`atom.h`), dynamic array helper (`darray.h`), libc file/string/memory functions.
- **Integration role:** Exercises string interning hot-path in isolation, repeatedly rebuilding the table to include allocation+hashing costs.
- **Risks:** Uses host-specific dictionary path (benchmark may fail on systems without it); `atom_intern(..., strlen(*worditer) - 1, ...)` truncates each word and can underflow for empty strings.
- **Study notes:** Cleanup is explicit and complete (`free` each word + `darray_free`); elapsed output comes from shared `bench_elapsed_str`.

## `sources/input/libxkbcommon/bench/bench.c`
- **Purpose:** Shared timing/statistics backend for bench executables.
- **Important symbols/config:** `bench_start/stop` (gettimeofday-based), `bench_start2/stop2` (clock_gettime with `best_clock`), `bench_elapsed`, `bench_elapsed_str`, `predictPerturbed`.
- **Dependencies:** `bench.h`; `../src/utils.h` for `MAX`; `math.h` (`sqrtl`, `llroundl`); platform branches for POSIX vs Windows.
- **Integration role:** Provides both raw elapsed timing and uncertainty estimation used by the adaptive `BENCH` macro.
- **Risks:** `asprintf` portability; clock source precision varies by platform; Windows path uses custom `gettimeofday` approximation.
- **Study notes:** `predictPerturbed` injects timer precision bounds to avoid overconfident stdev estimates.

## `sources/input/libxkbcommon/bench/bench.h`
- **Purpose:** Public benchmark helper interface + adaptive benchmarking macro.
- **Important symbols/config:** `struct bench_time`, `struct bench`, `struct estimate`; macros `bench_time_elapsed_microseconds/nanoseconds`; `BENCH(...)` loop.
- **Dependencies:** Relies on `predictPerturbed` and `MAX` being available to translation units using `BENCH`.
- **Integration role:** Standardizes benchmark structure across files and supports “run until relative stdev target met.”
- **Risks:** Macro-heavy control flow can be hard to debug; assumes timing monotonicity and valid `MAX` macro.
- **Study notes:** `BENCH` doubles iteration count until `est.stdev < target_stdev * est.elapsed`, then scales estimate per-iteration.

## `sources/input/libxkbcommon/bench/compile-keymap.c`
- **Purpose:** Benchmark keymap compile (or serialize, with `KEYMAP_DUMP`) from file/RMLVO with either fixed iterations or adaptive stdev.
- **Important symbols/config:** `DEFAULT_ITERATIONS=3000`, `DEFAULT_STDEV=0.05`; CLI options (`--iter`, `--stdev`, format/serialization flags, RMLVO fields); `load_keymap`.
- **Dependencies:** `xkbcommon` API (`xkb_context`, `xkb_keymap_*`), bench utilities, local `utils.h`/`keymap-formats.h`, `getopt_long`, fd redirection APIs.
- **Integration role:** Main performance harness for realistic keymap parse/serialize workflows; can be built as `compile-keymap` and `dump-keymap`.
- **Risks:** `load_keymap` ignores its `flags` parameter and hardcodes `XKB_KEYMAP_COMPILE_NO_FLAGS`; silencing stdout/stderr via `dup2` may hide useful failures; behavior differs significantly between `KEYMAP_DUMP` and default path.
- **Study notes:** Non-dump mode preloads input into memory (`map_file` or serialized string) to reduce I/O noise in timing.

## `sources/input/libxkbcommon/bench/compose-traversal.c`
- **Purpose:** Compare compose-table traversal implementations: internal `for_each` recursion vs iterator API.
- **Important symbols/config:** `BENCHMARK_ITERATIONS=1000`; arg `"foreach"` toggles traversal mode.
- **Dependencies:** `xkbcommon-compose` API, test helpers (`test_get_context`, `test_get_path`), `compose-iter.h`, bench utilities.
- **Integration role:** Targets traversal overhead only (table compiled once, traversed many times).
- **Risks:** Depends on test asset path `locale/en_US.UTF-8/Compose`; benchmark includes iterator allocation/free in iterator mode.
- **Study notes:** Quiet logging is enabled to reduce logging overhead during runs.

## `sources/input/libxkbcommon/bench/compose.c`
- **Purpose:** Benchmark compose table compilation throughput from Compose file.
- **Important symbols/config:** `BENCHMARK_ITERATIONS=1000`; loop does `fseek` + `xkb_compose_table_new_from_file` + unref.
- **Dependencies:** `xkbcommon-compose`, test helpers, bench utilities.
- **Integration role:** Measures parser/compile cost (not traversal), reusing one opened file handle.
- **Risks:** File-backed benchmark sensitive to filesystem/cache behavior; assumes rewind via `fseek` always succeeds.
- **Study notes:** Context logging is muted before benchmarking to limit noise.

## `sources/input/libxkbcommon/bench/custom-parsers.c`
- **Purpose:** Benchmark custom numeric parsers (`parse_*`) against `strtol` on a synthetic mixed corpus.
- **Important symbols/config:** `DEFAULT_STDEV=0.05`; helper `parse_keysym_hex` (legacy comparator); huge embedded number corpus in source comments; adaptive `BENCH`.
- **Dependencies:** Local `utils.h`, `utils-numbers.h`, bench utilities, `getopt_long`, file mapping helpers.
- **Integration role:** Performance regression/progress check for internal integer parsing primitives.
- **Risks:** Input corpus is tied to this source file (`__FILE__`), so edits alter benchmark workload; `strtol` baseline may include locale/implementation variability.
- **Study notes:** Uses volatile accumulators (`dummy32/dummy64`) to prevent optimizer removing parsing loops.

## `sources/input/libxkbcommon/bench/key-proc.c`
- **Purpose:** Compare legacy key processing API vs modern machine/events API under randomized key up/down stream.
- **Important symbols/config:** `BENCHMARK_ITERATIONS=3000000`; `bench_legacy_api` vs `bench_modern_api`; chooses keymap from stdin or fixed RMLVO.
- **Dependencies:** `xkbcommon` core APIs (`xkb_state`, `xkb_machine`, `xkb_events`), test/tool helpers, bench utilities.
- **Integration role:** End-to-end state update throughput benchmark for server-side key event processing models.
- **Risks:** Uses `rand()` seeded by wall-clock time, reducing reproducibility; modern path measures event extraction/update overhead in addition to key processing.
- **Study notes:** Accumulator variables are volatile to retain side effects and avoid dead-code elimination.

## `sources/input/libxkbcommon/bench/keysym-case-mappings.c`
- **Purpose:** Benchmark keysym case mapping/test functions over iterator-provided keysyms.
- **Important symbols/config:** `BENCHMARK_ITERATIONS=300`; `functions[]` union-based descriptor for two function-pairs; runs with explicit-only and full keysym sets.
- **Dependencies:** Public `xkbcommon` and private `src/keysym.h` (`-DENABLE_PRIVATE_APIS` required), keysym iterator from test support, bench utilities.
- **Integration role:** Micro-benchmark for Unicode/case classification and mapping helpers used in keysym handling.
- **Risks:** Depends on private APIs and internal iterator behavior; union field reuse relies on identical call signatures.
- **Study notes:** Iterator unref assignment pattern avoids dangling-pointer warnings.

## `sources/input/libxkbcommon/bench/meson.build`
- **Purpose:** Registers all benchmark executables in Meson.
- **Important symbols/config:** `bench_env` sets `top_srcdir`; conditional benchmarks for `getopt_long` and `enable-x11`; `dump-keymap` uses `-DKEYMAP_DUMP`; `keysym-case-mappings` uses `-DENABLE_PRIVATE_APIS`.
- **Dependencies:** `test_dep` for most benches, `x11_test_dep` for X11 bench.
- **Integration role:** Build-time orchestration and feature gating for portable benchmark coverage.
- **Risks:** Platform capability checks may silently skip benches, affecting comparability across environments.
- **Study notes:** `compile-keymap.c` is reused for two targets (`compile-keymap` and `dump-keymap`) via compile-time flag.

## `sources/input/libxkbcommon/bench/rules.c`
- **Purpose:** Benchmark rules resolution (`RMLVO -> KcCGST component names`) with fixed/adaptive iteration modes.
- **Important symbols/config:** `DEFAULT_ITERATIONS=20000`, `DEFAULT_STDEV=0.05`; CLI for RMLVO fields plus `--iter`/`--stdev`; `xkb_components_from_rules_names`.
- **Dependencies:** `xkbcommon`, internal `xkbcomp/rules.h`, test defaults/macros, bench utilities, `getopt_long`.
- **Integration role:** Isolates rules engine cost separate from full keymap compilation.
- **Risks:** Manual freeing of each `kccgst` string is required every iteration; input option combinations can materially change measured code paths.
- **Study notes:** Enforces layout/variant consistency (variant without layout rejected).

## `sources/input/libxkbcommon/bench/rulescomp.c`
- **Purpose:** Legacy/simple benchmark: repeatedly compile keymap from fixed rules tuple.
- **Important symbols/config:** `BENCHMARK_ITERATIONS=1000`; `test_compile_rules(... "evdev","pc104","us","","")`.
- **Dependencies:** Test helpers, `xkbcommon`, bench utilities.
- **Integration role:** Coarse compile throughput check with minimal CLI/config complexity.
- **Risks:** Hardcoded input reduces scenario coverage; includes setup/teardown each iteration.
- **Study notes:** Straight-line benchmark, useful as a baseline against newer, configurable benches.

## `sources/input/libxkbcommon/bench/x11.c`
- **Purpose:** Benchmark obtaining keymap+state from live X server device repeatedly.
- **Important symbols/config:** `BENCHMARK_ITERATIONS=2500`; XKB extension setup/version checks; `xkb_x11_keymap_new_from_device` and `xkb_x11_state_new_from_device`.
- **Dependencies:** `xcb`/`xcb-xkb`, `xkbcommon-x11`, bench utilities.
- **Integration role:** Measures X11 integration overhead (round-trips/device fetch path), gated by `enable-x11`.
- **Risks:** Requires running X server and valid core keyboard; external system load/latency can dominate timing variance.
- **Study notes:** Robust early-exit error handling for connection, extension setup, and device discovery paths.

