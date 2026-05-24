# Research: sources/base-system/shadow/tests/usertools/useradd/28_useradd_usage-U_with-g/data/usage.out

Source group: `group-007808-ea5aeb3c2769`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/28_useradd_usage-U_with-g/data/usage.out`

### Purpose
This file is an **expected-output fixture** for a `useradd` test case validating that `-U` (`--user-group`) and `-g` (`--gid`) are mutually incompatible.  
It captures both:
- the specific error line: `useradd: options -U and -g conflict`
- the full usage/help text shown after the error.

### Important symbols / configuration surface
- Conflict under test: `-U` vs `-g`.
- Usage modes encoded in output:
  - `useradd [options] LOGIN`
  - `useradd -D`
  - `useradd -D [options]`
- Option inventory in help text acts as a snapshot of CLI surface (e.g., `-K`, `-R`, `-Z`, `-N`, etc.), including wording and alignment.

### Dependencies
- Depends on `useradd` help/error formatting from the built shadow `useradd` binary.
- Depends on test harness behavior that compares command output to this fixture (likely exact or near-exact match).
- Indirectly locale-sensitive: expected English strings imply tests likely run with controlled locale.

### Integration role
- Serves as a **golden file** in the `useradd` testsuite.
- Detects regressions in:
  - argument conflict validation (`-U` with `-g`)
  - emitted diagnostics and usage text contract.

### Risks / fragility
- High brittleness to harmless text changes (spacing, wrapping, punctuation, option description edits).
- CLI help evolution can break this test even if functional behavior is still correct.
- Potential localization issues if locale is not fixed in test environment.

### Study notes
- This fixture is best interpreted as a **behavior + interface contract** test, not just logic validation.
- When updating `useradd` option docs/help formatting, expect this file (and similar fixtures) to require synchronized updates.
- If reducing brittleness is desired, compare key lines (`conflict` message + key usage line) rather than full help block.

