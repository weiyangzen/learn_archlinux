# Research: sources/base-system/util-linux/tests/expected/lslocks/lslocks-flock-sh+HOLDERS

Source group: `group-009350-b8b610316c87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/expected/lslocks/filter`
- Purpose: Golden-output regression for `lslocks -Q` filtering, including a prior PID-column crash case (`PID: 0`).
- Important symbols/config: Filter fields exercised are `PID`, `PATH`, `SIZE`, `TYPE`, `MODE`, plus `START`/`END` for fcntl-specific checks; size aliases `4096` vs `4K` are both validated.
- Dependencies: Test harness command `test_mkfds` to create lock fixtures; `lslocks` query parser/evaluator and output formatting.
- Integration role: Verifies that matching queries emit lock lines and non-matching queries emit nothing, across `FLOCK` and `OFDLCK` cases.
- Risks: Fragile if filter semantics, unit parsing, or type names change; relies on placeholder-style expectations (`...`, `$START`, `$END`) managed by harness logic.
- Study notes: Split into three logical blocks: generic flock filters, byte-count fcntl filters, and fcntl range (`START`/`END`) comparisons.

## `sources/base-system/util-linux/tests/expected/lslocks/lslocks-flock-ex`
- Purpose: Expected output for exclusive `FLOCK` (`WRITE`) display.
- Important symbols/config: Column set check via `COMMAND,TYPE,SIZE,MODE,START,END` with `--raw --noheadings`; separate `PATH` assertion line.
- Dependencies: `test_mkfds` fixture generator; `util-linux-lslocks-target-file` path fixture.
- Integration role: Confirms baseline rendering of exclusive flock lock records.
- Risks: Output-format coupling (raw field order and spacing).
- Study notes: Single-lock, single-path scenario.

## `sources/base-system/util-linux/tests/expected/lslocks/lslocks-flock-ex+HOLDERS`
- Purpose: Expected output for exclusive `FLOCK` including `HOLDERS`.
- Important symbols/config: Adds `HOLDERS` column; encoded multi-holder string `1,test_mkfds,17\x0a1,test_mkfds,18`.
- Dependencies: Holder-aware output mode in `lslocks`; same `test_mkfds` fixture path.
- Integration role: Validates holder-list serialization in raw output.
- Risks: Sensitive to holder ordering/encoding changes.
- Study notes: Confirms two holder entries are emitted in one escaped field.

## `sources/base-system/util-linux/tests/expected/lslocks/lslocks-flock-sh`
- Purpose: Expected output for shared `FLOCK` (`READ`) display.
- Important symbols/config: Same raw/noheading column contract; `PATH` checked separately.
- Dependencies: `test_mkfds`, target-file fixture.
- Integration role: Covers shared-mode flock rendering, complementing exclusive case.
- Risks: Same formatting brittleness as other golden tests.
- Study notes: Mirrors `flock-ex` structure with mode switched to `READ`.

## `sources/base-system/util-linux/tests/expected/lslocks/lslocks-flock-sh+HOLDERS`
- Purpose: Shared `FLOCK` case with `HOLDERS` column.
- Important symbols/config: Holder field present with two escaped newline-separated entries.
- Dependencies: Holder discovery and raw formatter.
- Integration role: Ensures shared lock holder output path is stable.
- Risks: Holder IDs/PID-like tokens can be brittle if harness behavior changes.
- Study notes: Structural twin of `flock-ex+HOLDERS` in `READ` mode.

## `sources/base-system/util-linux/tests/expected/lslocks/lslocks-lease-w`
- Purpose: Expected output for write lease (`LEASE WRITE`).
- Important symbols/config: Uses same `COMMAND,TYPE,SIZE,MODE,START,END` and `PATH` checks.
- Dependencies: Lease support in lock fixture creation and `lslocks` type mapping.
- Integration role: Adds lease-type coverage beyond flock/posix/ofd locks.
- Risks: Lease behavior may vary by kernel/features, making portability a concern.
- Study notes: Single-record lease sanity case.

## `sources/base-system/util-linux/tests/expected/lslocks/lslocks-lease-w+HOLDERS`
- Purpose: Lease write case including `HOLDERS`.
- Important symbols/config: Adds `HOLDERS` output with encoded two-entry holder list.
- Dependencies: Same as lease-w plus holder-column support.
- Integration role: Validates lease rows participate in holder formatting path.
- Risks: Same serialization-order fragility as other `+HOLDERS` fixtures.
- Study notes: Checks column extension, not lease filtering logic.

## `sources/base-system/util-linux/tests/expected/lslocks/lslocks-ofd--w`
- Purpose: Expected output for `OFDLCK` write-only 1-byte lock.
- Important symbols/config: Fixture line `OFDLCK 1B WRITE 0 0`; standard raw column and path assertions.
- Dependencies: OFD lock support in kernel/test helper and `lslocks`.
- Integration role: Type-specific rendering test for OFD write mode.
- Risks: Byte-size and range interpretation changes could break golden output.
- Study notes: Minimal OFD single-lock case.

## `sources/base-system/util-linux/tests/expected/lslocks/lslocks-ofd--w+HOLDERS`
- Purpose: OFD write case with holder column.
- Important symbols/config: `HOLDERS` added with escaped multi-entry value.
- Dependencies: OFD holder reporting path.
- Integration role: Ensures OFD rows include holder metadata correctly.
- Risks: Same holder serialization brittleness.
- Study notes: Direct extension of `lslocks-ofd--w`.

## `sources/base-system/util-linux/tests/expected/lslocks/lslocks-ofd-r-`
- Purpose: Expected output for `OFDLCK` read-only 1-byte lock.
- Important symbols/config: Fixture line `OFDLCK 1B READ 0 0`; raw column and path checks.
- Dependencies: OFD read-lock fixture + `lslocks` display.
- Integration role: Read-mode complement to OFD write fixture.
- Risks: Formatting and mode-label coupling.
- Study notes: Symmetric with `ofd--w` except lock mode.

## `sources/base-system/util-linux/tests/expected/lslocks/lslocks-ofd-r-+HOLDERS`
- Purpose: OFD read case with holders.
- Important symbols/config: Includes `HOLDERS` with encoded two-record holder list.
- Dependencies: Holder enumeration in OFD context.
- Integration role: Confirms holder output for OFD read locks.
- Risks: Test may fail on any holder-order normalization change.
- Study notes: Mirror of OFD write+holders scenario.

## `sources/base-system/util-linux/tests/expected/lslocks/lslocks-ofd-rw`
- Purpose: Expected output for mixed OFD read+write locks in one scenario.
- Important symbols/config: Two fixtures (`READ 0 0` and `WRITE 2 2`) and two expected path lines.
- Dependencies: Multi-lock fixture setup and deterministic row emission.
- Integration role: Verifies multiple OFD rows are emitted and path appears per row.
- Risks: Row ordering assumptions and overlap/range semantics can make test flaky.
- Study notes: Only file here explicitly validating multi-row same-type output.

## `sources/base-system/util-linux/tests/expected/lslocks/lslocks-ofd-rw+HOLDERS`
- Purpose: Mixed OFD read+write scenario with holder metadata on both rows.
- Important symbols/config: Two `test_mkfds` lines each with same encoded holders payload.
- Dependencies: Multi-row holder formatting.
- Integration role: Combines multi-lock and `HOLDERS` coverage.
- Risks: High coupling to row order and duplicated holder-string formatting.
- Study notes: Stresses repeated-holder rendering across multiple rows.

## `sources/base-system/util-linux/tests/expected/lslocks/lslocks-posix--w`
- Purpose: Expected output for `POSIX` write-only 1-byte lock.
- Important symbols/config: Fixture `POSIX 1B WRITE 0 0`; standard raw columns + path check.
- Dependencies: POSIX lock fixture path and `lslocks` type mapping.
- Integration role: POSIX write baseline in lock-type matrix.
- Risks: Same golden-format brittleness; no holder variant here in provided set.
- Study notes: Parallel to OFD/POSIX read/write singles.

## `sources/base-system/util-linux/tests/expected/lslocks/lslocks-posix-r-`
- Purpose: Expected output for `POSIX` read-only 1-byte lock.
- Important symbols/config: Fixture `POSIX 1B READ 0 0`; raw columns and path assertions.
- Dependencies: POSIX read lock creation and reporting.
- Integration role: Completes POSIX single-mode pair.
- Risks: Mode label or size-format changes break expected text.
- Study notes: Structural twin of `posix--w` with mode switch.

## `sources/base-system/util-linux/tests/expected/lslocks/lslocks-posix-rw`
- Purpose: Expected output for mixed POSIX read+write locks.
- Important symbols/config: Two fixture records (`READ 0 0`, `WRITE 2 2`) and two path lines expected.
- Dependencies: Multi-lock emission in POSIX context.
- Integration role: POSIX analogue to OFD mixed-mode coverage.
- Risks: Ordering sensitivity for multi-row golden outputs.
- Study notes: Confirms path output is per lock record, not per file.

