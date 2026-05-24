# Research: sources/base-system/shadow/tests/grouptools/groupadd/26_groupadd_-o_without_-g/data/groupadd.err

Source group: `group-006113-3c15d53b1814`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/26_groupadd_-o_without_-g/data/groupadd.err`

### Purpose
This file is an expected stderr fixture for a `groupadd` test case (`26_groupadd_-o_without_-g`).  
It captures the command usage/help text shown when `groupadd` is invoked with an invalid/unsupported option combination (here suggested by the path: `-o` without `-g`).

### Important symbols / configuration
- Command synopsis: `Usage: groupadd [options] GROUP`
- Options documented in output:
  - `-g/--gid`, `-o/--non-unique` (core pair relevant to this test name)
  - `-f`, `-K`, `-p`, `-r`, `-R`, `-h`
- Semantics visible in text:
  - `-o` allows duplicate GID, but implies meaningful use only with explicit `-g`.

### Dependencies
- Depends on `groupadd` binary behavior/output from the Shadow suite.
- Depends on exact help/usage formatting and wording emitted to stderr.
- Implicitly sensitive to build/version and possibly localization settings.

### Integration role
- Acts as a golden output file in the test harness for `grouptools/groupadd`.
- Verifies CLI UX contract (error-path usage text) rather than group database mutation behavior.

### Risks
- High brittleness to harmless upstream wording/spacing/line-wrap changes.
- Potential locale-related failures if test environment is not pinned (message language/format).
- If option help text evolves, test may fail despite functional correctness.

### Study notes
- Confirm alongside companion expected files (`stdout`, exit code) to fully understand assertion scope.
- Cross-check nearby tests for `-o`/`-g` combinations to see whether this case validates parsing rules vs runtime validation.
- If maintaining tests, consider normalizing whitespace or matching key lines only to reduce fragility.

