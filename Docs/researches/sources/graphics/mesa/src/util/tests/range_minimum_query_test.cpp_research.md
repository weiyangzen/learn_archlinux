# Research: sources/graphics/mesa/src/util/tests/range_minimum_query_test.cpp

Source group: `group-021790-92e0507c4704`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/util/tests/bitset_test.cpp`
- Purpose: Validates `util/bitset.h` macros for fixed-size bitsets (32/64/128), including set/clear, range ops, logic ops, and shifts.
- Important symbols/configuration: `BITSET_DECLARE`, `BITSET_SET/CLEAR/TEST`, `BITSET_SET_RANGE(_INSIDE_WORD)`, `BITSET_AND/OR/NOT`, `BITSET_SHL/SHR`, `BITSET_FFS`.
- Dependencies: GoogleTest + Mesa bitset macro API.
- Integration role: Protects low-level bit manipulation used widely in compiler/util codepaths.
- Risks: Mostly 128-bit-focused; behavior for other atypical sizes/architectures is less exercised.
- Study notes: Good reference for inclusive range semantics and cross-word boundary expectations.

### `sources/graphics/mesa/src/util/tests/blob_test.cpp`
- Purpose: Tests blob serialization/deserialization helpers and reader safety.
- Important symbols/configuration: `blob_write_*`, `blob_read_*`, `blob_reserve_bytes`, overwrite APIs, `reader.overrun`, alignment-sensitive `intptr` read/write.
- Dependencies: `blob.h`, `util/ralloc.h`, `mesa-gtest-extras.h`.
- Integration role: Ensures robust binary packing for caches/IR serialization-like flows.
- Risks: Uses pointer roundtrip (`intptr_t`) that is process-local by design; not cross-process format validation.
- Study notes: Includes both correctness and stress (`BigObjects`) for realloc behavior.

### `sources/graphics/mesa/src/util/tests/cache_test.cpp`
- Purpose: Comprehensive test suite for shader disk cache backends and policies.
- Important symbols/configuration: `disk_cache_create/get/put/remove`, `disk_cache_wait_for_idle`; env flags like `MESA_SHADER_CACHE_*`, `MESA_DISK_CACHE_*`; modes: multi-file, single-file (FOZ), database, combined RO/RW FOZ.
- Dependencies: disk cache modules, filesystem APIs (`nftw`, `mkdir`, `rename`, `unlink`), optional `inotify` (`FOZ_DB_UTIL_DYNAMIC_LIST`), OS option helpers.
- Integration role: Verifies cache creation, persistence across instances, eviction, disable paths, old-cache deletion, and RO+RW composition.
- Risks: Environment/file-system heavy; timing-sensitive async writes and inotify paths can be flaky on unusual platforms.
- Study notes: This file doubles as behavioral spec for cache env var precedence and backend feature differences.

### `sources/graphics/mesa/src/util/tests/dag_test.cpp`
- Purpose: Validates DAG edge insertion and bottom-up traversal ordering.
- Important symbols/configuration: `dag_create`, `dag_init_node`, `dag_add_edge`, `dag_add_edge_max_data`, `dag_traverse_bottom_up`.
- Dependencies: `util/dag.h`, `util_dynarray`, `ralloc`.
- Integration role: Guards graph-processing correctness for passes depending on DAG traversal.
- Risks: Only acyclic, deterministic sample graphs; cycle behavior is not covered here.
- Study notes: `add_edge_max_data` semantics (dedupe child + max edge data) are explicitly tested.

### `sources/graphics/mesa/src/util/tests/fast_idiv_by_const_test.cpp`
- Purpose: Verifies fast division-by-constant transforms (unsigned/signed, 8/16/32/64-bit).
- Important symbols/configuration: `util_compute_fast_udiv_info`, `util_compute_fast_sdiv_info`, `util_fast_udiv32*`, randomized tests (`RAND_TEST_ITERATIONS=100000`), brute-force 8-bit space.
- Dependencies: `fast_idiv_by_const.h`, `bigmath.h`, `u_math.h`.
- Integration role: Protects arithmetic lowering used by compiler backends and optimized codegen.
- Risks: Random tests can miss edge cases; reproducibility depends on `rand()` behavior.
- Study notes: Includes two unsigned algorithms (`add_sat` and `mul_add`) plus signed high-multiply model checks.

### `sources/graphics/mesa/src/util/tests/fast_urem_by_const_test.cpp`
- Purpose: Tests fast `n % d` via precomputed remainder magic.
- Important symbols/configuration: `REMAINDER_MAGIC(d)`, `util_fast_urem32`, random and hardcoded edge cases.
- Dependencies: `fast_urem_by_const.h`.
- Integration role: Ensures remainder optimization correctness in performance-sensitive integer paths.
- Risks: 32-bit-only coverage here.
- Study notes: Comments note assert-based internal checking plus `EXPECT_EQ` for release-safety.

### `sources/graphics/mesa/src/util/tests/float8_test.cpp`
- Purpose: Validates float8 conversions (`e4m3fn`, `e5m2`) and rounding boundaries.
- Important symbols/configuration: `_mesa_e4m3fn_to_float`, `_mesa_e5m2_to_float`, inverse converters, full 256-entry LUTs, RTNE border tests.
- Dependencies: `util/float8.h`, `u_math.h`.
- Integration role: Locks down numeric encoding/decoding behavior used in reduced-precision paths.
- Risks: LUTs are large and hardware-derived (“Navi48 output”); future spec/hardware interpretation changes would require synchronized updates.
- Study notes: Exact roundtrip for all 256 encoded values is explicitly required.

### `sources/graphics/mesa/src/util/tests/gc_alloc_tests.cpp`
- Purpose: Confirms `gc_alloc_size` returns correctly aligned allocations.
- Important symbols/configuration: `HEADER_ALIGN` varies by 32/64-bit build; loops over size and alignment.
- Dependencies: `util/ralloc.h` GC APIs.
- Integration role: Guards allocator alignment guarantees needed by typed/object allocations.
- Risks: Only alignment is tested, not lifetime/GC pressure behavior.
- Study notes: Good quick sanity test for ABI-sensitive alignment rules.

### `sources/graphics/mesa/src/util/tests/half_float_test.cpp`
- Purpose: Extensive half-float conversion tests: limits, NaN/Inf handling, roundtrip, and rounding modes.
- Important symbols/configuration: `_mesa_half_to_float(_slow)`, `_mesa_float_to_half(_slow)`, float16 conversion variants (`rtne/rtz/ru/rd`), double variants, `IEEE754_2008_NAN` gating.
- Dependencies: `util/half_float.h`, `u_math.h`, `u_cpu_detect.h`.
- Integration role: Protects numerical correctness across software/hardware conversion paths.
- Risks: Platform-dependent NaN signaling behavior causes conditional disabling; expected on some legacy arch conventions.
- Study notes: Includes randomized tie-case generation for precise rounding-mode validation.

### `sources/graphics/mesa/src/util/tests/int_min_max.cpp`
- Purpose: Verifies integer min/max helpers for arbitrary bit widths.
- Important symbols/configuration: `u_intN_min`, `u_intN_max`, `u_uintN_max` for standard and custom widths (24/12/10).
- Dependencies: `util/macros.h`.
- Integration role: Guards generic bit-width math utilities used broadly in format/packing code.
- Risks: Focused on returned constants; no dynamic overflow-path behavior.
- Study notes: Useful canonical expected constants for non-standard widths.

### `sources/graphics/mesa/src/util/tests/linear_test.cpp`
- Purpose: Tests linear allocator basic behavior and string helpers.
- Important symbols/configuration: `linear_context`, `linear_alloc_child`, `linear_strdup`, `linear_strcat`, `linear_asprintf_rewrite_tail`, `linear_context_with_opts`.
- Dependencies: `util/ralloc.h` linear allocator API.
- Integration role: Validates arena-style allocation assumptions used in transient build paths.
- Risks: No explicit OOM-path assertions.
- Study notes: `AvoidWasteAfterLargeAlloc` documents intended contiguous small-allocation behavior after large allocation.

### `sources/graphics/mesa/src/util/tests/list_test.cpp`
- Purpose: Verifies intrusive list iterator safety contracts (safe vs non-safe iterators under mutation).
- Important symbols/configuration: `list_for_each_entry(_safe)(_rev)`, `list_del`, `list_delinit`, macro-generated normal and death tests.
- Dependencies: `util/list.h`, `util/macros.h`.
- Integration role: Enforces debug-time misuse detection for list iteration patterns.
- Risks: Death tests are `#ifndef NDEBUG`; release builds won’t catch misuse this way.
- Study notes: Strong documentation-by-test for which iterator to use when deleting current/neighbor nodes.

### `sources/graphics/mesa/src/util/tests/lut_test.cpp`
- Purpose: Tests LUT expression construction/transforms for boolean logic tables.
- Important symbols/configuration: `UTIL_LUT2/3`, `util_lut*_invert`, `invert_source`, `swap_sources`, `util_lut3_to_str`.
- Dependencies: `util/lut.h`; skipped on MSVC (`#if !defined(_MSC_VER)`).
- Integration role: Protects bit-logic transformation helpers used by optimization/lowering code.
- Risks: String-form expectations may need updates if pretty-printer canonicalization changes.
- Study notes: Good compact examples of source inversion/swap algebra.

### `sources/graphics/mesa/src/util/tests/mesa-blake3_test.cpp`
- Purpose: Confirms Mesa BLAKE3 wrapper produces expected digest/format output.
- Important symbols/configuration: `_mesa_blake3_compute`, `_mesa_blake3_format`, `BLAKE3_KEY_LEN`, `BLAKE3_HEX_LEN`, parameterized vectors.
- Dependencies: `mesa-blake3.h`, GoogleTest parameterized tests.
- Integration role: Ensures stable key hashing for cache keys and related identity operations.
- Risks: Small fixed vector set; broad collision/streaming behavior not exercised here.
- Study notes: Acts as regression guard for wrapper formatting and output byte order.

### `sources/graphics/mesa/src/util/tests/os_mman_test.cpp`
- Purpose: Minimal smoke test for OS mmap abstraction on POSIX.
- Important symbols/configuration: `os_mmap`, `os_munmap`, `PROT_READ|PROT_WRITE`, `MAP_SHARED`.
- Dependencies: `util/detect_os.h`, `util/os_mman.h`; only built on `DETECT_OS_POSIX`.
- Integration role: Verifies wrapper is operational.
- Risks: Only tests success path with tiny mapping; no protection/offset/error cases.
- Study notes: Basic ABI availability check.

### `sources/graphics/mesa/src/util/tests/process_test.c`
- Purpose: C test binary validating process name and executable path helpers.
- Important symbols/configuration: `util_get_process_name`, `util_get_process_exec_path`, env overrides `MESA_PROCESS_NAME`, `BUILD_FULL_PATH`.
- Dependencies: `u_process.h`, `os_misc.h`, OS path handling.
- Integration role: Ensures runtime process introspection works for config/logging selection.
- Risks: Depends on build-system-provided `BUILD_FULL_PATH`; path normalization quirks are platform-sensitive.
- Study notes: Uses custom failure reporting and returns nonzero on mismatch (not gtest).

### `sources/graphics/mesa/src/util/tests/range_minimum_query_test.cpp`
- Purpose: Validates RMQ preprocessing/query against naive minimum scan.
- Important symbols/configuration: `range_minimum_query_table_*` APIs; deterministic RNG seed (`1337`); widths 0..255.
- Dependencies: `range_minimum_query.h`, `ralloc`, `<random>`.
- Integration role: Guards correctness of RMQ acceleration data structure.
- Risks: Performance not benchmarked; only 32-bit unsigned table values.
- Study notes: Exhaustive interval checks per width (`i..j`) provide strong correctness coverage.

### `sources/graphics/mesa/src/util/tests/rb_tree_test.cpp`
- Purpose: Deep test coverage for RB tree operations and interval-tree overlay.
- Important symbols/configuration: insert/remove/search/sloppy search, iteration macros (forward/reverse/safe), `rb_tree_validate`, `uinterval_tree_*`.
- Dependencies: `rb_tree.h`, `macros.h`, GoogleTest + `assert`.
- Integration role: Core container correctness guard for ordered maps/interval queries.
- Risks: Heavy reliance on `assert`; behavior in non-assert builds may hide some checks.
- Study notes: Explicitly tests stable ordering for equal keys and neighbor correctness for sloppy lookup misses.

### `sources/graphics/mesa/src/util/tests/register_allocate_test.cpp`
- Purpose: Tests register-class conflict modeling and serialization/deserialization.
- Important symbols/configuration: `ra_alloc_reg_set`, `ra_alloc_reg_class`, `ra_alloc_contig_reg_class`, `ra_class_allocations_conflict`, `ra_set_serialize/deserialize`.
- Dependencies: register allocation internals + `util/blob.h` + `ralloc`.
- Integration role: Protects allocator constraints used by backend codegen.
- Risks: Synthetic class layouts; real ISA-specific classes may add untested complexity.
- Study notes: `thumb_*` tests are especially informative for overlapping multi-width register classes.

### `sources/graphics/mesa/src/util/tests/roundeven_test.cpp`
- Purpose: Verifies tie-to-even rounding for float/double around half-step boundaries.
- Important symbols/configuration: `_mesa_roundevenf`, `_mesa_roundeven`, `nextafter[f]`, bitwise equality via `memcmp`.
- Dependencies: `rounding.h`, `macros.h`, math library.
- Integration role: Guards precise rounding behavior required by shading/math semantics.
- Risks: Focuses on representative boundaries, not exhaustive domain.
- Study notes: Includes symmetric negative-value checks.

### `sources/graphics/mesa/src/util/tests/set_test.cpp`
- Purpose: Tests Mesa hash-set APIs: add/search/remove/clear/clone/search_or_add.
- Important symbols/configuration: `_mesa_set_create`, `_mesa_set_add/search/remove/remove_key/clone/search_or_add`, iterator macros.
- Dependencies: `util/set.h`, `util/hash_table.h`.
- Integration role: Validates fundamental container behavior used across util/compiler code.
- Risks: No adversarial hash-collision stress beyond simple cases.
- Study notes: `search_or_add` test captures pointer-identity behavior for equal-by-value keys.

### `sources/graphics/mesa/src/util/tests/sparse_array_test.cpp`
- Purpose: Multithreaded correctness test for sparse array allocation/get logic.
- Important symbols/configuration: `util_sparse_array_init/get/validate/finish`, C11 threads, varying node sizes over runs.
- Dependencies: `util/sparse_array.h`, `c11/threads.h`.
- Integration role: Ensures lock-safe sparse storage behavior under concurrent writes.
- Risks: Uses `rand()` without explicit seeding; coverage is probabilistic.
- Study notes: Post-join validation asserts each slot is either untouched `0` or correctly set to its index.

### `sources/graphics/mesa/src/util/tests/sparse_bitset_test.cpp`
- Purpose: Tests sparse bitset set/test/clear/dup/merge/iteration behavior.
- Important symbols/configuration: `u_sparse_bitset_*` APIs, `U_SPARSE_BITSET_FOREACH_SET`, RB-tree node count.
- Dependencies: `util/sparse_bitset.h`.
- Integration role: Guards scalable sparse-bit tracking used where dense bitsets are too costly.
- Risks: Primarily functional checks; no high-contention or huge-randomized stress.
- Study notes: `merge` test also validates change-detection return value (`true` when new bits added).

### `sources/graphics/mesa/src/util/tests/string_buffer_test.cpp`
- Purpose: Validates dynamic string buffer append/printf/clear semantics.
- Important symbols/configuration: `_mesa_string_buffer_create/append/printf/append_char/clear/destroy`.
- Dependencies: `util/string_buffer.h`.
- Integration role: Protects text-building utility used in diagnostics and formatting paths.
- Risks: Checks happy-path behavior; no explicit allocation-failure testing.
- Study notes: Starts with tiny initial capacity to force growth paths early.

### `sources/graphics/mesa/src/util/tests/timespec_test.cpp`
- Purpose: Covers timespec arithmetic, conversions, serialization helpers, and overflow handling.
- Important symbols/configuration: `timespec_add/sub`, to/from nsec/usec/msec/proto, `timespec_add_nsec` overflow flag, `TIME_T_MAX`, `timespec_get`.
- Dependencies: `util/timespec.h`, C11 time wrappers.
- Integration role: Ensures consistent time math for scheduling/timeouts/stats code.
- Risks: Real-time checks (`timespec_get`/`time`) can be timing-sensitive but test uses slack.
- Study notes: Overflow semantics in `timespec_add_nsec` are explicitly validated.

### `sources/graphics/mesa/src/util/tests/u_atomic_test.cpp`
- Purpose: Type-generic tests for atomic primitives (assignment, CAS, xchg, inc/dec/add variants).
- Important symbols/configuration: `p_atomic_*` API across signed/unsigned widths and bool.
- Dependencies: `u_atomic.h`, typed gtest suites.
- Integration role: Validates cross-platform atomic abstraction semantics.
- Risks: Single-threaded functional tests; no memory-order stress/perf characterization.
- Study notes: Good behavior spec for return-value conventions of `fetch_add`, `inc_return`, etc.

### `sources/graphics/mesa/src/util/tests/u_call_once_test.cpp`
- Purpose: Multithread validation of one-time initialization helpers.
- Important symbols/configuration: `util_call_once_data_slow`, `util_call_once_data`, `util_call_once`, `once_flag`, `util_once_flag`.
- Dependencies: C11 threads, atomics, `u_call_once.h`.
- Integration role: Ensures thread-safe singleton/init execution paths.
- Risks: Shared statics across threads are intentional; test assumes runtime/thread lib correctness.
- Study notes: Verifies each target increment happens exactly once despite repeated calls per thread.

### `sources/graphics/mesa/src/util/tests/u_debug_stack_test.cpp`
- Purpose: Exercises stack capture/print/dump APIs and capture persistence.
- Important symbols/configuration: `debug_backtrace_capture/print/dump`, noinline + frame-pointer attributes, optional `open_memstream` test.
- Dependencies: `u_debug_stack.h`, POSIX memstream for one test.
- Integration role: Protects debug backtrace tooling used in diagnostics/crash analysis.
- Risks: Output content is platform/compiler dependent; tests mostly sanity-level.
- Study notes: `capture_not_overwritten` specifically targets old Android single-global-capture pitfalls.

### `sources/graphics/mesa/src/util/tests/u_debug_test.cpp`
- Purpose: Tests debug option parsing and once-cached option macros, including multithread reads.
- Important symbols/configuration: `debug_get_option`, `debug_get_bool_option`, `debug_get_num_option`, `DEBUG_GET_ONCE_*_OPTION` macros.
- Dependencies: `util/u_debug.h`, `util/os_misc.h`, C11 threads.
- Integration role: Ensures environment-driven configuration is parsed and cached correctly.
- Risks: Once-cached getters intentionally ignore later env changes; tests reflect that behavior.
- Study notes: Includes broad truthy/falsy string parsing cases.

### `sources/graphics/mesa/src/util/tests/u_dl_test.cpp`
- Purpose: Tests dynamic-library helper for resolving path from function pointer.
- Important symbols/configuration: `util_dl_get_path_from_proc`, platform capability checks (`HAVE_DLADDR`/Windows).
- Dependencies: `util/u_dl.h`.
- Integration role: Sanity-checks dynamic symbol/path lookup abstraction.
- Risks: Binary yes/no capability test; no path-content validation.
- Study notes: Expected result depends strictly on platform support macro configuration.

### `sources/graphics/mesa/src/util/tests/u_memstream_test.cpp`
- Purpose: Verifies memstream open/write/flush/reset lifecycle behavior.
- Important symbols/configuration: `u_memstream_open/get/flush/close`, fixture-managed buffer reset.
- Dependencies: `memstream.h`, stdio.
- Integration role: Ensures in-memory stream utility works for code paths expecting `FILE*`.
- Risks: Focuses on normal operation; no failure injection.
- Study notes: Multiple flushes and post-reset writes are explicitly covered.

### `sources/graphics/mesa/src/util/tests/u_printf_test.cpp`
- Purpose: Tests custom `u_printf` decoding of a packed argument buffer and format table.
- Important symbols/configuration: `u_printf`, `u_printf_info`, `util_printf_next_spec_pos`, vector-backed synthetic input protocol.
- Dependencies: `util/u_printf.h`, `util/memstream.h`, C++ STL vectors.
- Integration role: Protects GPU/trace-style deferred formatting pipeline correctness.
- Risks: Assumes test-built packing matches runtime producer format exactly.
- Study notes: Covers mixed scalar/string/vector formatting and escaped `%` handling.

### `sources/graphics/mesa/src/util/tests/u_qsort_test.cpp`
- Purpose: Validates context-aware `util_qsort_r` behavior.
- Important symbols/configuration: comparator with context (`CONTEXT_CHECK`), sorted output assertion.
- Dependencies: `util/u_qsort.h`.
- Integration role: Ensures portable qsort wrapper correctly passes user context.
- Risks: Simple integer case only.
- Study notes: Useful minimal template for `util_qsort_r` usage.

### `sources/graphics/mesa/src/util/tests/u_ycbcr_test.cpp`
- Purpose: Comprehensive correctness tests for RGB↔YCbCr matrices and range adjustments.
- Important symbols/configuration: `util_get_*_matrix`, BT.601/709/2020 coeffs, `util_get_full_range_coeffs`, `util_get_narrow_range_coeffs`, `util_ycbcr_adjust_*`.
- Dependencies: `util/u_ycbcr.h`, `macros.h`.
- Integration role: Validates color conversion math used in video/image pipelines.
- Risks: Numerical tolerance-based checks (`EXPECT_NEAR`) may be sensitive to implementation precision changes.
- Study notes: Includes forward, inverse, and roundtrip tests in full/narrow range with mixed bit depths.

### `sources/graphics/mesa/src/util/tests/vector_test.cpp`
- Purpose: Tests ring-buffer vector behavior: add/remove, growth, iteration, rollover safety.
- Important symbols/configuration: `u_vector_init/add/remove/length/finish`, manual `head/tail` override for rollover simulation.
- Dependencies: `util/u_vector.h`.
- Integration role: Guards queue-like dynamic container behavior.
- Risks: Test uses specific internal fields (`head/tail`), so structural refactors may require test updates.
- Study notes: Growth assertion checks doubling policy and element order preservation after wraparound.

### `sources/graphics/mesa/src/util/tests/xmlconfig.cpp`
- Purpose: Tests DRI XML option parsing/querying, drirc matching, and env override precedence.
- Important symbols/configuration: `driParseOptionInfo`, `driQueryOption*`, `driParseConfigFiles`, `driInjectExecName`, `WITH_XMLCONFIG`-gated expectations.
- Dependencies: `driconf.h`, `util/xmlconfig.h`, `util/os_misc.h`.
- Integration role: Ensures runtime driver/app/engine option resolution is correct and stable.
- Risks: Heavily environment/path dependent; conditional behavior differs when XMLCONFIG support is disabled.
- Study notes: `drirc_init` helper encodes matching dimensions (driver, kernel DRM, exec/app/engine names + versions), making precedence rules explicit.

