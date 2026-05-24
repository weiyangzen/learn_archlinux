# Research: sources/base-system/procps/testsuite/slabtop.test/slabtop.exp

Source group: `group-004405-cd594cbe4835`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/procps/testsuite/slabtop.test/slabtop.exp`

### Purpose
Expect/DejaGnu test script for `procps` `slabtop` CLI behavior.  
It validates:
- basic help output
- invalid option combination handling (`-d` with `-o`)
- sort behavior across all supported `-s` keys, gated on `/proc/slabinfo` availability

### Important symbols and configuration
- `set slabtop ${topdir}src/slabtop`  
  Points tests to the built binary under test, not system-installed `slabtop`.
- Header regex components:
  - `avst`, `used`, `pct` build reusable fragments.
  - `slabtop_header` is a strict multiline-ish regex for slabtop summary + table header.
- `sort_tests` list (triples): `flag`, human description, row regex with a captured sort column.
  - Flags covered: `a b c l o s u`
  - Per-flag regex captures the key field expected to be descending.
- `/proc/slabinfo` gate:
  - If unreadable, marks suite unsupported rather than failing.
  - Otherwise iterates all sort tests.

### Dependencies
- DejaGnu/Expect runtime and helper procedures (`expect_pass`, `expect_table_dsc`, `unsupported`) from the surrounding procps testsuite harness.
- Linux procfs at `/proc/slabinfo` for data-backed sort tests.
- Built `slabtop` binary at `${topdir}src/slabtop`.

### Integration role
This is a command-level conformance test in procps testsuite:
- verifies error messaging and option parsing consistency
- verifies table rendering format stability enough for regex matching
- verifies sort ordering semantics for each sort mode

### Risks and fragility
- Regex strictness is high; output format changes (spacing, units, capitalization, integer vs decimal size formatting) can break tests without functional regressions.
- `slabtop_header` was revised (older commented regex expects `K` size units in summary; active regex uses integers there), indicating historical format churn.
- Runtime data variability from kernel slab allocator may introduce edge instability if row format changes subtly.
- Hard dependency on `/proc/slabinfo` readability limits portability to constrained/containerized environments.

### Study notes
- `expect_table_dsc` is central: inspect its implementation to understand exactly how descending-order validation is performed from captured groups.
- Compare tested sort flags with `slabtop --help` to confirm coverage completeness and detect missing/new flags.
- If modern procps changed summary units/format, this file is a likely maintenance hotspot.

