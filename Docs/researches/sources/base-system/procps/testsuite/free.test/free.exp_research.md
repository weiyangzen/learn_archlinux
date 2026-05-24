# Research: sources/base-system/procps/testsuite/free.test/free.exp

Source group: `group-004394-8e96af1aaa2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/procps/testsuite/free.test/free.exp`

**Purpose**
- Expect/Tcl test script validating `src/free` CLI output formats and argument handling against live `/proc/meminfo`.
- Confirms both normal report layout and option-specific variants (`-b`, scale flags, `-l`, `-t`, `-v`, `-c`, `-L`).

**Important symbols/configuration**
- `free`: target binary path (`${topdir}src/free`).
- `meminfo`: captured from `cat /proc/meminfo`; extracts `memtotal_kb` and `swaptotal_kb` via `regexp`.
- `free_header`: shared regex for column header (`total/used/free/shared/buff/cache/available`).
- `memtotal`, `swaptotal`: byte totals derived from KiB for `-b` and reused for divisor-based tests.
- `foreach {arg divisor}`: covers binary (`-k/-m/-g`) and SI (`--kilo/--mega/--giga`) scaling semantics.
- Harness calls: `spawn`, `expect_pass`, `expect_continue` (provided by surrounding testsuite framework, not defined here).

**Dependencies**
- Runtime dependency on Linux procfs (`/proc/meminfo`) and current kernel memory reporting fields.
- Depends on Expect/Tcl test harness conventions and helper procs (`expect_pass`, etc.).
- Depends on `free` output text format and error-string wording.

**Integration role**
- Acts as regression coverage for `free` output contract:
  - Numeric unit conversion correctness.
  - Presence of optional sections (`Low/High`, `Total`, `Comm`).
  - Repeat count validation (negative/zero rejected; positive emits multiple headers/data).
  - Single-line mode token layout (`-L`).
- Likely executed by procps testsuite during `make check`/CI.

**Risks**
- Format brittleness: strict regexes can break on intentional wording/layout changes.
- Locale/message risk: checks exact English error text (with optional `lt-` prefix), so i18n or message edits can fail tests.
- Environment sensitivity: relies on `/proc/meminfo` availability/shape; non-Linux or constrained containers may fail.
- Incomplete coverage: human-readable `-h` test is commented out, leaving that mode unverified.

**Study notes**
- Useful pattern: derive expected totals from `/proc/meminfo` at runtime to avoid host-specific constants.
- Anchored regexes (`^...`) enforce full-structure checks while allowing dynamic numeric fields (`\d+`).
- `expect_continue` + `expect_pass` in `-c 2` test verifies repeated output behavior rather than single snapshot correctness.

