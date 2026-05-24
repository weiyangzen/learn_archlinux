# Research: sources/base-system/lvm2/test/unit/metadata_security_t.c

Source group: `group-003872-2423765ad95a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/test/unit/Makefile`
- **Purpose:** Builds and runs the LVM2 unit-test binary from all unit sources.
- **Important symbols/config:** `UNIT_SOURCE`, `UNIT_TARGET`, `UNIT_DEPENDS`, `UNIT_OBJECTS`, `CLEAN_TARGETS`; `USE_TRACKING` gates dependency includes.
- **Dependencies:** Top-level make variables/libraries (`LVMINTERNAL_LIBS`, `LVMLIBS`, `top_*`); links against internal libs.
- **Integration role:** Produces `test/unit/unit-test`; `run-unit-test` creates a temp dir and runs tests with adjusted `LD_LIBRARY_PATH`.
- **Risks:** Assumes include-from-top-level context; runtime env sensitivity (`LVM_TEST_DIR`, shared library path).

### `sources/base-system/lvm2/test/unit/bcache_t.c`
- **Purpose:** Unit-tests core `bcache` behavior with a fully mocked `io_engine`.
- **Important symbols/config:** `mock_engine`, `mock_call`, `mock_io`; expectation helpers (`_expect_*`), fixture sizes (`small`/`large`), flags (`GF_DIRTY`, `GF_ZERO`).
- **Dependencies:** `lib/device/bcache.h`, list primitives (`dm_list`), test framework macros.
- **Integration role:** Registers many `/base/device/bcache/*` tests, covering create/evict/prefetch/flush/invalidate/abort/error handling and regressions.
- **Risks:** Strict call-order assertions can be brittle; mock wait behavior is simplified (`FIXME` notes limited completion/error control).

### `sources/base-system/lvm2/test/unit/bcache_utils_t.c`
- **Purpose:** Validates byte-range utility APIs on top of `bcache` (`read/write/zero/set bytes`) with real temp files.
- **Important symbols/config:** `T_BLOCK_SIZE=TEST_PAGE_SIZE`, `NR_BLOCKS=64`, `INIT_PATTERN`; `_flush_and_invalidate` optimization replacing costly recreate.
- **Dependencies:** `bcache` + sync/async engine constructors; filesystem syscalls (`mkstemp`, `open`, `O_DIRECT`).
- **Integration role:** Registers mirrored async and sync suites under `/base/device/bcache/utils/...`.
- **Risks:** Behavior differs on tmpfs fallback (no `O_DIRECT`); random pattern generator can reduce reproducibility; large IO path coverage but still file-system dependent.

### `sources/base-system/lvm2/test/unit/bitset_t.c`
- **Purpose:** Tests devmapper bitset operations.
- **Important symbols/config:** `NR_BITS=137`; tests for iteration (`dm_bit_get_first/next`), equality, and bitwise AND.
- **Dependencies:** `libdm` bitset and memory pool (`dm_pool_create`).
- **Integration role:** Adds `/base/data-struct/bitset/*` tests.
- **Risks:** Small deterministic dataset; does not stress very large bitsets/performance.

### `sources/base-system/lvm2/test/unit/config_t.c`
- **Purpose:** Tests config tree parse/clone/cascade semantics.
- **Important symbols/config:** In-file config strings `conf` and `overlay`; checks path lookup and override behavior.
- **Dependencies:** `dm_config_*` APIs from `libdm`.
- **Integration role:** Adds `/metadata/config/*` tests for parser correctness and tree composition.
- **Risks:** Known parser limitation is documented but not enforced (commented list assertions).

### `sources/base-system/lvm2/test/unit/daemon_stray_t.c`
- **Purpose:** Verifies stray FD cleanup logic keeps `FD_CLOEXEC` descriptors and closes leaked non-`CLOEXEC` ones.
- **Important symbols/config:** `_daemon_close_descriptor`, `daemon_close_stray_fds`, `custom_fds`.
- **Dependencies:** `libdaemon/server/daemon-stray.h`, `lib/misc/lvm-file.h`, fd syscalls.
- **Integration role:** Adds `/daemon/stray-fds/*` security/robustness tests.
- **Risks:** `O_CLOEXEC`-guarded cases are conditional; depends on platform fd semantics.

### `sources/base-system/lvm2/test/unit/dmhash_t.c`
- **Purpose:** Basic hash-table insertion/lookup/iteration test.
- **Important symbols/config:** `dm_hash_insert_binary`, `dm_hash_get_num_entries`, `dm_hash_get_first/next`.
- **Dependencies:** `libdm` hash implementation.
- **Integration role:** Adds `/base/data-struct/hash/insert`.
- **Risks:** Very narrow coverage (no delete/collision edge cases explicitly asserted).

### `sources/base-system/lvm2/test/unit/dmlist_t.c`
- **Purpose:** Tests list splicing correctness.
- **Important symbols/config:** `dm_list_splice`, `dm_list_size`.
- **Dependencies:** `libdm` list primitives.
- **Integration role:** Adds `/base/data-struct/list/splice`.
- **Risks:** Single happy-path test only.

### `sources/base-system/lvm2/test/unit/dmstatus_t.c`
- **Purpose:** Parses DM mirror/raid status strings and validates decoded fields.
- **Important symbols/config:** `dm_get_status_mirror`, `dm_get_status_raid`; checks health chars, region counts, mode strings.
- **Dependencies:** `libdm` status parsers + memory pool.
- **Integration role:** Adds `/device-mapper/mirror/status` and `/device-mapper/raid/status`.
- **Risks:** String-format coupling; limited malformed-input coverage here.

### `sources/base-system/lvm2/test/unit/framework.c`
- **Purpose:** Implements minimal unit-test framework runtime helpers.
- **Important symbols/config:** `test_fail` (longjmp), `test_suite_create/destroy`, `register_test`.
- **Dependencies:** `framework.h`, `dm_list`.
- **Integration role:** Core infrastructure used by all unit test files.
- **Risks:** Longjmp-based failure flow can skip cleanup if fixture logic is incorrect.

### `sources/base-system/lvm2/test/unit/framework.h`
- **Purpose:** Defines test framework types, assertions, and shared constants.
- **Important symbols/config:** `struct test_suite`, `struct test_details`, `T_ASSERT*`, `test_k`, `TEST_PAGE_SIZE`.
- **Dependencies:** `libdm` list types; libc `setjmp`, `sysconf`.
- **Integration role:** Common header for all tests and runner.
- **Risks:** `T_ASSERT_EQUAL` casts to `long long` (type-width assumptions for some comparisons).

### `sources/base-system/lvm2/test/unit/io_engine_t.c`
- **Purpose:** Tests async IO engine behavior and interactions with `bcache`.
- **Important symbols/config:** IO constants (`SECTOR_SIZE`, `BLOCK_SIZE_SECTORS`), `_test_destroy_after_fork`, `_test_wait_eintr`.
- **Dependencies:** `bcache`, `lvm-signal` handling, fork/wait/signals, async engine creation.
- **Integration role:** Adds `/base/device/bcache/io-engine/*` tests including regression around `io_destroy` ownership and EINTR behavior.
- **Risks:** Timing/signal tests can be flaky on slow or highly loaded systems.

### `sources/base-system/lvm2/test/unit/matcher_data.h`
- **Purpose:** Provides large static regex pattern and expected-match datasets.
- **Important symbols/config:** `dev_patterns`, `nonprint_patterns`, `random_patterns`, `devices`, `nonprint`.
- **Dependencies:** Consumed by `matcher_t.c`.
- **Integration role:** Test corpus for regex matcher correctness and fingerprint stability.
- **Risks:** Very large hardcoded fixture is difficult to audit/update; expected outputs tightly bind matcher behavior.

### `sources/base-system/lvm2/test/unit/matcher_t.c`
- **Purpose:** Tests regex compiler/matcher behavior, including invalid patterns and deterministic fingerprints.
- **Important symbols/config:** `make_scanner`, `dm_regex_fingerprint` constants, `test_kabi_query`.
- **Dependencies:** `libdm` regex APIs; datasets from `matcher_data.h`.
- **Integration role:** Adds `/base/regex/*` tests covering matching semantics and parser rejection.
- **Risks:** Fingerprint assertions are intentionally brittle to implementation changes.

### `sources/base-system/lvm2/test/unit/metadata_security_t.c`
- **Purpose:** Security regression tests for metadata parsing bounds/overflow checks with CRC-valid crafted payloads.
- **Important symbols/config:** `_build_label`, `_build_mda_header`, label/MDA/rlocn boundary tests.
- **Dependencies:** layout/label/CRC/xlate headers from core metadata stack.
- **Integration role:** Adds `/base/metadata/security/*` tests that act as exploit-prevention tripwires.
- **Risks:** Some checks assert dangerous value relationships directly rather than full parse failure in that same test path.

### `sources/base-system/lvm2/test/unit/percent_t.c`
- **Purpose:** Validates percent encoding/formatting near 0% and 100%.
- **Important symbols/config:** `DM_PERCENT_0`, `DM_PERCENT_100`, `dm_percent_to_float`, `dm_percent_to_round_float`.
- **Dependencies:** `libdm` percent and formatting helpers.
- **Integration role:** Adds `/base/formatting/percent/*` tests.
- **Risks:** Focused on boundary formatting; broader numeric edge cases not covered.

### `sources/base-system/lvm2/test/unit/radix_tree_t.c`
- **Purpose:** Extensive functional/regression tests for radix-tree insert/lookup/remove/iterate and destructor behavior.
- **Important symbols/config:** `radix_tree_is_well_formed` invariants; scenario tests (`bcache-scenario*`), prefix/value-chain overwrite tests.
- **Dependencies:** `lib/datastruct/radix-tree.h`, `container_of`, test framework.
- **Integration role:** Major validation suite for a core data structure used by bcache-like keying patterns.
- **Risks:** Uses random key generation in many tests; deterministic seeds are only applied in some paths.

### `sources/base-system/lvm2/test/unit/run.c`
- **Purpose:** Unit-test executable entrypoint (discover, filter, sort, list, run).
- **Important symbols/config:** `register_all_tests`, regex filter `_filter`, path tree printer `_print_path_delta`, `setjmp` failure handling.
- **Dependencies:** `units.h`, POSIX regex, framework global `test_k`.
- **Integration role:** Orchestrates all suites; CLI supports `run`/`list` and optional regex pattern.
- **Risks:** Regex compile failure exits process; fixture lifecycle correctness depends on each suite.

### `sources/base-system/lvm2/test/unit/string_t.c`
- **Purpose:** Tests selected string utility helpers.
- **Important symbols/config:** `test_strncpy`, `test_asprint`; disabled scaffold for pool-based tests.
- **Dependencies:** `dm_strncpy`, `dm_asprintf` from `libdm`.
- **Integration role:** Adds `/base/data-struct/string/*` tests.
- **Risks:** Coverage is minimal; many string helpers remain untested.

### `sources/base-system/lvm2/test/unit/unit-test.sh`
- **Purpose:** Shell wrapper to run unit tests within LVM2 test harness.
- **Important symbols/config:** Sources `lib/inittest` with skip flags; runs `aux unittest run`.
- **Dependencies:** LVM2 integration test framework scripts/utilities.
- **Integration role:** Bridges unit binary into broader test automation.
- **Risks:** Relies on harness functions/environment; not standalone.

### `sources/base-system/lvm2/test/unit/units.h`
- **Purpose:** Central declaration and registration list for all unit suites.
- **Important symbols/config:** `register_all_tests` and per-suite prototypes.
- **Dependencies:** `framework.h`; every `_tests` provider function.
- **Integration role:** Single aggregation point used by `run.c`.
- **Risks:** Manual list maintenance; missing registration silently drops suites.

### `sources/base-system/lvm2/test/unit/vdo_stats_t.c`
- **Purpose:** Tests parsing of VDO stats blob into normalized structs, including mode and field-presence checks.
- **Important symbols/config:** `_test_stats_str` large fixture; `_expected_labels` tripwire; `DM_VDO_STATS_BASIC/FULL`.
- **Dependencies:** `dm_vdo_stats_parse` and related `libdm` VDO structures.
- **Integration role:** Adds `/device-mapper/vdo/stats/*` coverage for parser stability.
- **Risks:** Depends on kernel/userspace label naming; field label drift intentionally fails tests.

### `sources/base-system/lvm2/test/unit/vdo_t.c`
- **Purpose:** Tests tokenized parsing of VDO status lines (good and bad cases).
- **Important symbols/config:** `struct example_good/bad`, `_check_good/_check_bad`, `_status_eq`.
- **Dependencies:** `dm_vdo_status_parse` and VDO enums in `libdm`.
- **Integration role:** Adds `/device-mapper/vdo/status/*` parser validation.
- **Risks:** String grammar is strict; future status format changes will require test updates.

