# Research: sources/base-system/util-linux/tests/expected/fincore/count.nosize.recursive

Source group: `group-009324-09e94d35e546`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/fincore/cachestat`
- **Purpose:** Golden output shape for `fincore` cachestat JSON-like mode; verifies only two aggregate fields are emitted.
- **Important symbols/config:** `total_size`, `dirty_size`, both as `<validated>` placeholders (value checked by validator, not fixed literal).
- **Dependencies:** Test harness with placeholder-aware comparison; kernel/cache state provider for cachestat values.
- **Integration role:** Guards output contract stability for machine-readable cachestat reporting.
- **Risks:** Field rename/order/format drift will break tests; dynamic values require robust validator logic.
- **Study notes:** Confirm where `<validated>` is resolved and whether extra keys are allowed or rejected.

### `sources/base-system/util-linux/tests/expected/fincore/count.16384`
- **Purpose:** Expected output for page-count mode on 16 KiB page-size environments across many file/cache scenarios.
- **Important symbols/config:** Markers `[ NON EXISTING FILE ]`, `[ MULTIPLE FILES ]`; headers `PAGES SIZE FILE`; per-invocation `return value: N`; fixture names encode cache pattern (`incore`, `directio`, `mixed`, `sparse`).
- **Dependencies:** `fincore` counting behavior, 16 KiB page assumptions, fixture generator that creates sparse/direct-IO variants.
- **Integration role:** Validates single-file, multi-file, error path, and window-boundary handling in one baseline.
- **Risks:** Highly platform-sensitive (page size, direct I/O semantics); brittle if output ordering or wording changes.
- **Study notes:** Boundary checks: `PAGESIZE-1 -> 1 page`, `JUST_PAGESIZE -> 1`, `WINDOW_SIZE` vs `WINDOW_SIZE + 1 page`.

### `sources/base-system/util-linux/tests/expected/fincore/count.16384.recursive`
- **Purpose:** Recursive-scan expectations for 16 KiB pages.
- **Important symbols/config:** `[ RECURSIVE SCAN ]`, summary header `PAGES SIZE FILE`, directory-prefixed fixtures (`i_dir/...`), `return value: 0`.
- **Dependencies:** Recursive traversal mode in `fincore`; deterministic fixture directory content.
- **Integration role:** Confirms recursion emits per-file rows and summary framing correctly.
- **Risks:** Traversal order differences across filesystems/locales can cause false failures.
- **Study notes:** Compare ordering behavior with other recursive baselines to detect sort-policy assumptions.

### `sources/base-system/util-linux/tests/expected/fincore/count.4096`
- **Purpose:** Same scenario matrix as `count.16384`, specialized for 4 KiB pages.
- **Important symbols/config:** Same markers/headers; page/size expectations scaled to 4096-byte pages.
- **Dependencies:** 4 KiB page-size runtime or harness selecting this baseline.
- **Integration role:** Ensures page-size-dependent arithmetic is correct for common Linux default page size.
- **Risks:** Cache residency and direct-I/O behavior can vary with kernel/filesystem; output text coupling remains strict.
- **Study notes:** Large-window values (`134213632`, `134217728`) are key arithmetic checkpoints.

### `sources/base-system/util-linux/tests/expected/fincore/count.4096.recursive`
- **Purpose:** Recursive expectations for 4 KiB pages.
- **Important symbols/config:** `[ RECURSIVE SCAN ]`, `PAGES SIZE FILE`, `i_dir/*` fixtures.
- **Dependencies:** Recursive mode plus 4 KiB page-count math.
- **Integration role:** Confirms recursive report formatting and values for 4 KiB baseline.
- **Risks:** Non-deterministic traversal order may cause portability noise.
- **Study notes:** Cross-check with non-recursive file-level values for consistency.

### `sources/base-system/util-linux/tests/expected/fincore/count.65536`
- **Purpose:** Same count matrix for 64 KiB page-size systems.
- **Important symbols/config:** 64 KiB-sized boundary fixtures; very large window totals (`2147483648`) appear explicitly.
- **Dependencies:** 64 KiB page-size environment or harness mapping.
- **Integration role:** Protects correctness on architectures/distros using large base pages.
- **Risks:** Large-number handling near 2 GiB boundary can expose integer-width/format issues.
- **Study notes:** `WINDOW_SIZE` vs `WINDOW_SIZE + 1 page` lines are useful for overflow/regression checks.

### `sources/base-system/util-linux/tests/expected/fincore/count.65536.recursive`
- **Purpose:** Recursive expectations for 64 KiB pages.
- **Important symbols/config:** `[ RECURSIVE SCAN ]`, `PAGES SIZE FILE`, all returns `0`.
- **Dependencies:** Recursive traversal and 64 KiB arithmetic.
- **Integration role:** Completes page-size matrix coverage for recursive path.
- **Risks:** Same ordering sensitivity as other recursive outputs.
- **Study notes:** Keep aligned with `count.65536` fixture semantics.

### `sources/base-system/util-linux/tests/expected/fincore/count.err`
- **Purpose:** Error-message baseline for missing-file scenarios.
- **Important symbols/config:** Explicit stderr text `fincore: failed to open: ... No such file or directory`; section markers for single/multi-file and grand-total modes.
- **Dependencies:** Stable errno-to-message mapping and `fincore` error formatting.
- **Integration role:** Prevents regressions in diagnostics and failure-path coverage.
- **Risks:** Locale/message wording changes can break exact-match tests.
- **Study notes:** Verify test harness locale forcing (typically `C`) to keep message deterministic.

### `sources/base-system/util-linux/tests/expected/fincore/count.nosize`
- **Purpose:** Baseline for output mode omitting file size column.
- **Important symbols/config:** Header changes to `PAGES FILE`; rows drop `SIZE`; same scenario set and return-code expectations as count variants.
- **Dependencies:** `fincore` option/path that suppresses size output; same fixture set.
- **Integration role:** Validates alternate presentation mode while preserving counting semantics.
- **Risks:** Column-layout regressions (spacing/header) can fail tests despite correct counts.
- **Study notes:** Compare one-to-one with `count.*` files: only schema changes, not page-count logic.

### `sources/base-system/util-linux/tests/expected/fincore/count.nosize.recursive`
- **Purpose:** Recursive baseline for no-size output mode.
- **Important symbols/config:** `[ RECURSIVE SCAN ]`, `PAGES FILE`; notable ordering in scan block (`JUST_PAGESIZE` before `PAGESIZE_-1`).
- **Dependencies:** Recursive + no-size mode.
- **Integration role:** Ensures recursive formatting works under reduced-column schema.
- **Risks:** File ordering is especially fragile here because expected order differs from other recursive files.
- **Study notes:** Investigate whether ordering is intentional (sort key change) or incidental fixture-generation artifact.

### `sources/base-system/util-linux/tests/expected/fincore/count.total`
- **Purpose:** Baseline for grand-total aggregation modes: total **size** and total **pages**.
- **Important symbols/config:** `[ GRAND TOTAL SIZE ]` block ending with `11265 TOTAL`; `[ GRAND TOTAL PAGES ]` block ending with `14 TOTAL`; per-file rows precede totals.
- **Dependencies:** Correct aggregation logic in `fincore`; deterministic fixtures (`i_EMPTY`, `i_1b`, `i_1k`, etc.).
- **Integration role:** Verifies both aggregation dimensions and their formatting.
- **Risks:** Total calculation or label changes can silently affect downstream scripts if not caught.
- **Study notes:** Treat this as the primary oracle for aggregation behavior and final `TOTAL` line contract.

