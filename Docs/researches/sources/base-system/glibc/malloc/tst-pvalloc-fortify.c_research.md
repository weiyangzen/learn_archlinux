# Research: sources/base-system/glibc/malloc/tst-pvalloc-fortify.c

Source group: `group-002411-c1f2cd41eedb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/malloc/tst-memalign-2.c`
- **Purpose:** Verifies `memalign` chunk reuse in single-threaded mode across tcache and large-bin paths.
- **Important symbols/config:** `TestCase`, `tcache_allocs`/`large_allocs`, `TN`/`LN`, `CHECK` alignment macro, `malloc_usable_size`, `support_address_diff`.
- **Dependencies:** glibc malloc APIs; test helpers (`support/check.h`, `support/test-pointer.h`, `libc-pointer-arith.h`, `tst-malloc-aux.h`); `support/test-driver.c`.
- **Integration role:** Regression test for allocator internals: immediate tcache reuse, non-head tcache scan hits, and reuse of split/released large-bin fragments after unsorted-bin processing.
- **Risks:** Address reuse is allocator-state sensitive; test mitigates by using “majority” condition (`count > LN/2`) instead of exact match.
- **Study notes:** `malloc (60000)` is a forcing step to move unsorted chunks into size-segregated bins before reuse checks.

## `sources/base-system/glibc/malloc/tst-memalign-3.c`
- **Purpose:** Same reuse checks as `tst-memalign-2.c`, but run inside a created thread.
- **Important symbols/config:** `mem_test` worker, `xpthread_create`/`xpthread_join`, same `TestCase` arrays and `CHECK`.
- **Dependencies:** Adds pthread + `support/xthread.h` wrappers; otherwise same malloc/test support stack.
- **Integration role:** Ensures memalign reuse logic behaves correctly with per-thread tcache context and threaded test harness path.
- **Risks:** Uses global arrays for pointers, but only one worker thread executes, so no intended data race coverage.
- **Study notes:** Useful contrast file for isolating thread-wrapper effects from allocator logic (test body is near-identical to `-2`).

## `sources/base-system/glibc/malloc/tst-memalign.c`
- **Purpose:** API-level `memalign` semantics test (errors, alignment guarantees, edge sizes).
- **Important symbols/config:** `merror`, `errors`, `DIAG_*` pragmas to suppress large-allocation warnings, checks for `ENOMEM`/`EINVAL`, alignment rounding test (`257` -> `0x200` boundary).
- **Dependencies:** libc malloc APIs, `libc-diag.h`, `tst-malloc-aux.h`, legacy `test-skeleton.c`.
- **Integration role:** Guards historical bugfixes (overflow/error handling) and specified glibc behavior for zero-size and alignment.
- **Risks:** Relies on glibc-specific semantics (e.g., zero-size returns non-NULL), so not portable to all libcs.
- **Study notes:** Includes explicit regressions tied to old BZ issues (`#15857`, `#16038`).

## `sources/base-system/glibc/malloc/tst-mtrace.c`
- **Purpose:** Generates malloc/free activity under `mtrace` and validates the trace pipeline can be exercised.
- **Important symbols/config:** `mtrace()`, `tsearch`/`twalk`/`tdestroy`, global `FILE *fp`, `print` callback.
- **Dependencies:** `<mcheck.h>`, `<search.h>`, `_PATH_DEVNULL`, `test-skeleton.c`.
- **Integration role:** Producer side of mtrace test pair; shell wrapper post-processes generated leak file.
- **Risks:** Assumes execution from source directory (`fopen(__FILE__)`); aborts if environment differs.
- **Study notes:** Allocates lots of strings via `strdup`, deduplicates with binary tree, then frees via `tdestroy`.

## `sources/base-system/glibc/malloc/tst-mtrace.sh`
- **Purpose:** Runtime harness for `tst-mtrace` with debug malloc preload and leak-file parsing.
- **Important symbols/config:** `MALLOC_TRACE=...tst-mtrace.leak`, `LD_PRELOAD=.../libc_malloc_debug.so`, optional invocation of `malloc/mtrace` parser.
- **Dependencies:** Shell environment, built test binary, `libc_malloc_debug.so`, `mtrace` helper program.
- **Integration role:** Orchestrates env/setup that C test alone does not provide; converts raw trace to output file.
- **Risks:** Conditional parsing (`if ... -f mtrace`) means partial pass if parser binary absent; strict `set -e` with manual `status` handling.
- **Study notes:** Cleans temporary leak file via trap and final `rm -f`.

## `sources/base-system/glibc/malloc/tst-obstack.c`
- **Purpose:** Validates obstack object alignment behavior across increasing alignment masks.
- **Important symbols/config:** `obstack_chunk_alloc/free` macro overrides, `verbose_malloc/free`, loop doubling `align` from 2 to 64, `obstack_alignment_mask`.
- **Dependencies:** `<obstack.h>`, stdlib/stdio; `test-skeleton.c`.
- **Integration role:** Exercises obstack allocator integration with custom chunk allocators and alignment controls.
- **Risks:** Primarily observational (prints) plus result bitmask; no deep structural integrity checks.
- **Study notes:** Uses `obstack_finish` on empty object so initial alignment policy is applied before real allocations.

## `sources/base-system/glibc/malloc/tst-posix_memalign.c`
- **Purpose:** API conformance/regression tests for `posix_memalign`.
- **Important symbols/config:** Return-code-based checks (`ret`, not `errno`), pointer-preservation on failure, invalid alignment cases (`0x300`, `0`), overflow paths.
- **Dependencies:** libc allocator + `libc-diag.h`; `test-skeleton.c`.
- **Integration role:** Verifies POSIX-style contract differences from `memalign` (error return value and stricter alignment requirements).
- **Risks:** Some checks only validate return codes, not full allocator side effects beyond key cases.
- **Study notes:** Includes historical overflow regressions (`BZ #15857`, `#16038`).

## `sources/base-system/glibc/malloc/tst-pvalloc-fortify.c`
- **Purpose:** Regression for fortify interaction with `pvalloc` size rounding (bug 25401/25041 context).
- **Important symbols/config:** `_FORTIFY_SOURCE 2`, `pvalloc(5)`, `strcpy` into allocated region, `malloc_usable_size >= page size`, inline asm optimization barrier.
- **Dependencies:** `<malloc.h>`, `<support/check.h>`, `<support/xunistd.h>`, `support/test-driver.c`.
- **Integration role:** Ensures fortified builds do not emit/act on incorrect overflow diagnostics for valid `pvalloc` usage.
- **Risks:** Assumes page size >= 8 and glibc-specific `pvalloc` rounding semantics.
- **Study notes:** Focus is compiler/runtime interaction, not allocator reuse behavior.

## `sources/base-system/glibc/malloc/tst-pvalloc.c`
- **Purpose:** `pvalloc` behavior tests for overflow/error handling, zero-size, and page alignment.
- **Important symbols/config:** `merror` accumulator, `DIAG_*` warning suppression, `pvalloc(-1)`, `pvalloc(-pagesize)`, alignment bitmask check.
- **Dependencies:** malloc APIs, `libc-diag.h`, `tst-malloc-aux.h`, `test-skeleton.c`.
- **Integration role:** Regression guard for legacy `pvalloc` correctness and historical overflow bug (`BZ #15855`).
- **Risks:** Depends on glibc legacy API semantics; `pvalloc` is non-standard/obsolete in broader ecosystems.
- **Study notes:** Mirrors pattern used in `tst-valloc.c` for consistency.

## `sources/base-system/glibc/malloc/tst-realloc.c`
- **Purpose:** Validates core `realloc` semantics and regressions (failure behavior, content preservation, zero-size behavior).
- **Important symbols/config:** `FAIL_EXIT1`, `DIAG_*`, checks for `ENOMEM`, preserves old block after failed realloc, smoke loop using `malloc_usable_size`.
- **Dependencies:** malloc APIs, `support/check.h`, `support/test-pointer.h`, `tst-malloc-aux.h`, `test-skeleton.c`.
- **Integration role:** Broad behavioral contract test for glibc `realloc`, including practical non-move expansion scenario.
- **Risks:** “No move when expanding to usable size” is heuristic/smoke, not universal guarantee across all allocator states.
- **Study notes:** Uses content sentinels (`0x00`, `0xff`) to verify preserve-on-grow/shrink/failure properties.

## `sources/base-system/glibc/malloc/tst-reallocarray.c`
- **Purpose:** Tests overflow detection and realloc-like semantics of `reallocarray`.
- **Important symbols/config:** `reallocarray_nowarn` wrapper with GCC warning suppression, `max` arithmetic overflow cases, post-failure buffer integrity checks.
- **Dependencies:** malloc APIs, `support/check.h`, `libc-diag.h`, `tst-malloc-aux.h`, `support/test-driver.c`.
- **Integration role:** Validates safe multiplication semantics (`nmemb * size`) and compatibility with expected `realloc` behavior.
- **Risks:** Overflow cases rely on platform `size_t` width; test logic assumes common wraparound boundaries.
- **Study notes:** Explicitly confirms failure leaves original allocation untouched.

## `sources/base-system/glibc/malloc/tst-safe-linking.c`
- **Purpose:** Confirms corrupted tcache forward links are caught by Safe-Linking and reported with expected abort message.
- **Important symbols/config:** `check(...)` subprocess harness, retry loop (16 attempts), expected stderr string, `test_tcache` corruption via `memset`.
- **Dependencies:** `support/capture_subprocess.h`, `support/check.h`, `support/test-pointer.h`, standard signal/wait macros, `support/test-driver.c`.
- **Integration role:** Security regression test for allocator hardening diagnostics.
- **Risks:** Probabilistic setup (alignment chance); mitigated by retries. Error-string exact match is brittle to message text changes.
- **Study notes:** Uses `support_ptr_after_free` to normalize pointers when memory tagging is enabled.

## `sources/base-system/glibc/malloc/tst-scratch_buffer.c`
- **Purpose:** Validates scratch-buffer utility lifecycle, growth, preserve-growth, array-size resizing, and overflow/failure cleanup.
- **Important symbols/config:** `unchanged_array_size`, `array_size_must_fail`, `scratch_buffer_init/grow/grow_preserve/set_array_size/free`.
- **Dependencies:** `<scratch_buffer.h>`, `<support/check.h>`, `<array_length.h>`, `support/test-driver.c`.
- **Integration role:** Covers shared utility used by libc internals, especially safe dynamic temporary storage logic.
- **Risks:** Tests behavior contract but not allocator-level memory diagnostics (no leak checker in-file).
- **Study notes:** Strongly checks that failure paths restore inline buffer (`buf.data == buf.__space.__c`), preventing heap retention.

## `sources/base-system/glibc/malloc/tst-tcfree1.c`
- **Purpose:** Ensures immediate double-free in tcache-sized allocation aborts.
- **Important symbols/config:** two `free(x)` calls, `EXPECTED_SIGNAL SIGABRT`.
- **Dependencies:** malloc + `support/test-driver.c` signal-expectation harness.
- **Integration role:** Minimal negative test for tcache double-free detection.
- **Risks:** Very narrow scenario; does not cover list-depth or metadata-manipulation bypasses.
- **Study notes:** Failure path prints explicit “FAIL” message if abort does not occur.

## `sources/base-system/glibc/malloc/tst-tcfree2.c`
- **Purpose:** Ensures double-free detection works when target chunk is deep in/around a full tcache list.
- **Important symbols/config:** `COUNT 20`, allocate/free many small chunks, extra `free(ptrs[0])`, `EXPECTED_SIGNAL SIGABRT`.
- **Dependencies:** malloc + test-driver signal harness.
- **Integration role:** Extends tcache double-free coverage beyond head-of-list conditions.
- **Risks:** Depends on allocator/tcache bin sizing assumptions for chosen chunk size.
- **Study notes:** Crafted to exercise traversal/lookup logic when tcache is saturated.

## `sources/base-system/glibc/malloc/tst-tcfree3.c`
- **Purpose:** Regression test against false-positive double-free detection due to copied tcache “key” bytes.
- **Important symbols/config:** allocations `a`, `b`, large `c`; `support_ptr_after_free`; `memcpy` of freed-chunk metadata into other chunks.
- **Dependencies:** malloc, `string.h`, `support/test-pointer.h`, `support/test-driver.c`.
- **Integration role:** Validates robustness of “already in tcache” checks and bin validation logic (should **not** abort).
- **Risks:** Relies on implementation detail that key-like bytes may coincide; regression-specific.
- **Study notes:** BZ #23907 context in comments; intentionally creates adversarial metadata patterns.

## `sources/base-system/glibc/malloc/tst-tcfree4.c`
- **Purpose:** Tests a double-free bypass attempt where size metadata is altered via null-byte overwrite; expected to abort.
- **Important symbols/config:** off-by-one allocation via `malloc(strlen(payload))`, `strcpy` overwrite into adjacent metadata, second `free(second_chunk)`, `EXPECTED_SIGNAL SIGABRT`.
- **Dependencies:** malloc/string/stdio + test-driver signal harness.
- **Integration role:** Security regression for tcache double-free detection under metadata corruption.
- **Risks:** Highly layout-sensitive heap test; effectiveness depends on chunk adjacency and allocator internals.
- **Study notes:** Newer test (`2025+`) targeting a specific exploitation pattern, not general API behavior.

## `sources/base-system/glibc/malloc/tst-trim1.c`
- **Purpose:** Smoke test for `malloc_trim` under fragmented allocation patterns.
- **Important symbols/config:** global `arr[N]` with `N=10000`, random allocation sizes, selective frees (`i % 13 != 0`), two `malloc_trim(0)` calls.
- **Dependencies:** malloc/stdlib/stdio/string; `test-skeleton.c`.
- **Integration role:** Exercises trimming path after realistic churn and later large allocation.
- **Risks:** No strict assertions on memory returned to OS; mostly “does not fail/crash” signal.
- **Study notes:** Useful as stress workload template, less useful for deterministic pass/fail memory metrics.

## `sources/base-system/glibc/malloc/tst-valloc.c`
- **Purpose:** `valloc` API regression test for huge-size failure, overflow handling, zero-size success, and page alignment.
- **Important symbols/config:** `merror`/`errors`, `DIAG_*` around huge allocation, checks for `ENOMEM`, page-alignment bitmask.
- **Dependencies:** stdlib + `libc-diag.h` + `tst-malloc-aux.h`; `test-skeleton.c`.
- **Integration role:** Legacy API coverage parallel to `pvalloc`/`memalign` tests.
- **Risks:** `valloc` is legacy/non-portable; behavior expectations are glibc-specific.
- **Study notes:** Tracks historical overflow bug (`BZ #15856`) and aligns structurally with sibling allocator API tests.

