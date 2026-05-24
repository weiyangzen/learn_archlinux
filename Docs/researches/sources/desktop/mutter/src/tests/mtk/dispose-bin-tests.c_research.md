# Research: sources/desktop/mutter/src/tests/mtk/dispose-bin-tests.c

Source group: `group-011680-3f728c9aa764`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/tests/mtk/anonymous-file.c`
- **Purpose**: Unit-style executable validating `MtkAnonymousFile` behavior across private/shared map modes, especially memfd sealing and FD reuse semantics.
- **Important symbols/config**:
  - `HAVE_MEMFD_CREATE` gates memfd-specific assertions.
  - `READONLY_SEALS` expects `F_SEAL_SHRINK | F_SEAL_GROW | F_SEAL_WRITE`.
  - Helpers: `test_read_fd_mmap`, `test_write_fd`, `test_readonly_seals`, `test_write_read`, `test_open_write_read`.
  - Core API under test: `mtk_anonymous_file_new/open_fd/close_fd/free` with `MTK_ANONYMOUS_FILE_MAPMODE_PRIVATE` and `..._SHARED`.
- **Dependencies**: GLib assertions/utilities, POSIX (`mmap`, `open`, `write`, `fcntl`, `setrlimit`, `/proc/<pid>/fd/<fd>`), MTK public API.
- **Integration role**: Acts as regression coverage for low-level memory-backed file handling that likely underpins IPC/buffer-sharing paths in Mutter/MTK.
- **Risks / edge cases**:
  - Behavior differs strongly by compile-time `HAVE_MEMFD_CREATE`.
  - `RLIMIT_FSIZE` test is skipped in CI (`CI_JOB_ID`) and only exercised locally.
  - Test assumes Linux `/proc` fd path behavior.
  - Double-close pattern (`close_fd(fd)` twice in one branch) is intentional validation of ref/handle semantics but could mask misuse if API contract is unclear.
- **Study notes**: Good source for expected contract details: private mode should be immutable/read-only (with seals when memfd), shared mode writable for opened FD but not retroactively changing previously opened snapshot FD behavior.

## `sources/desktop/mutter/src/tests/mtk/dispose-bin-tests.c`
- **Purpose**: Verifies `MtkDisposeBin` stores dispose callbacks and executes them on `mtk_dispose_bin_dispose`.
- **Important symbols/config**:
  - Global probes: `destroy_called`, `destroyed_data`.
  - Tests: single add/dispose, multiple entries, empty bin disposal.
  - API: `mtk_dispose_bin_new/add/dispose`.
- **Dependencies**: GLib test framework and MTK API.
- **Integration role**: Guards cleanup/lifetime infrastructure used for batched object/resource destruction.
- **Risks / edge cases**:
  - Does not validate ordering of callbacks, idempotency of repeated `dispose`, or thread safety.
  - Uses stack/global flags only; no stress around re-entrancy.
- **Study notes**: Confirms minimum contract: each registered destroy notify is invoked with original `user_data`, and disposing an empty bin is safe.

## `sources/desktop/mutter/src/tests/mtk/meson.build`
- **Purpose**: Registers MTK unit test executables into test manifest.
- **Important symbols/config**:
  - Appends dictionaries to `test_cases` with `name`, `suite: 'unit'`, and source file.
  - Includes: `mtk-anonymous-file`, `mtk-dispose-bin`, `mtk-rectangle`, `mtk-region`, `mtk-time-utils`.
- **Dependencies**: Meson test harness conventions used by parent build system.
- **Integration role**: Entry point connecting source-level tests to CI/local `meson test`.
- **Risks / edge cases**:
  - Missing per-test environment guards here; platform-specific skipping must happen in code.
  - Manifest drift risk if files renamed without updating this list.
- **Study notes**: Useful map of MTK test surface; good starting index for broader subsystem coverage review.

## `sources/desktop/mutter/src/tests/mtk/rectangle-tests.c`
- **Purpose**: Broad property/example tests for `MtkRectangle` geometry operations.
- **Important symbols/config**:
  - `NUM_RANDOM_RUNS=10000`; random test data via `rand()` seeded by `time(NULL)`.
  - APIs tested: `MTK_RECTANGLE_INIT`, `mtk_rectangle_area/intersect/equal/overlap/horiz_overlap/vert_overlap/contains_rect/could_fit_rect/is_adjacent_to/contains_point`.
  - Includes deterministic scenario checks plus randomized invariants.
- **Dependencies**: C stdlib/time/math headers, GLib test framework, MTK geometry API.
- **Integration role**: Core correctness net for rectangle math used throughout layout/compositing calculations.
- **Risks / edge cases**:
  - Randomized tests are non-deterministic and may hinder reproducibility.
  - Coordinate/size ranges are moderate; no explicit overflow/extreme integer tests.
  - Uses `rand()` quality/portability limits.
- **Study notes**: Encodes expected geometry semantics (e.g., overlap equivalence, adjacency rules). Good reference when changing rectangle primitives.

## `sources/desktop/mutter/src/tests/mtk/region-tests.c`
- **Purpose**: Validates `MtkRegion` creation, containment, translation, equality, emptiness, extents behavior.
- **Important symbols/config**:
  - Tests: `test_region`, `test_contains_point`, `test_translate`.
  - `LARGE=32000` translation case mirrors a pixman-inspired regression pattern.
  - APIs: `mtk_region_create/_rectangle/_rectangles`, `mtk_region_union_rectangle`, `mtk_region_translate`, `mtk_region_get_extents`, `mtk_region_num_rectangles`, `mtk_region_equal`, `mtk_region_is_empty`, `mtk_region_contains_point`.
- **Dependencies**: GLib tests, MTK region/rectangle APIs.
- **Integration role**: Protects region algebra correctness, likely critical for damage tracking/clipping paths.
- **Risks / edge cases**:
  - Limited coverage for complex multi-rect normalization/merging and subtraction/intersection operations.
  - One large-value case exists, but broader overflow/boundary matrix is not covered.
- **Study notes**: Highlights invariant that opposite translations should round-trip region equivalence.

## `sources/desktop/mutter/src/tests/mtk/time-utils-tests.c`
- **Purpose**: Tests boundary extrapolation logic for periodic intervals in microseconds.
- **Important symbols/config**:
  - `interval_us = s2us(10)`; time base from `g_get_monotonic_time()`.
  - API under test: `mtk_extrapolate_next_interval_boundary(last, now, interval)`.
  - Assertions cover just-before, one-interval-behind, at-boundary, and zero-origin scenarios.
- **Dependencies**: GLib monotonic clock + assertions, MTK time utility macros/functions.
- **Integration role**: Verifies timing math likely used by scheduling/frame pacing logic.
- **Risks / edge cases**:
  - Uses live monotonic time; usually stable but still runtime-dependent.
  - No explicit negative interval/zero interval validation in this file.
  - 64-bit overflow or very long horizon behavior untested here.
- **Study notes**: Useful for understanding expected inclusive/exclusive boundary behavior (`+ interval - 1` vs exact boundary).

