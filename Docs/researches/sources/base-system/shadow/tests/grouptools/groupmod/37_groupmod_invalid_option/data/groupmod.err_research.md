# Research: sources/base-system/shadow/tests/grouptools/groupmod/37_groupmod_invalid_option/data/groupmod.err

Source group: `group-006299-73c0d04d3761`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/37_groupmod_invalid_option/data/groupmod.err`

**Purpose**
- Golden stderr fixture for a `groupmod` negative test (`invalid option` case).
- Verifies that passing unsupported flag `-Z` produces the expected error and usage/help output.

**Important symbols / configuration**
- Error line: `groupmod: invalid option -- 'Z'`.
- Usage line: `Usage: groupmod [options] GROUP`.
- Enumerated supported options in this build/test context:
  - `-g/--gid`
  - `-h/--help`
  - `-n/--new-name`
  - `-o/--non-unique`
  - `-p/--password`
  - `-R/--root`
- Formatting matters (line breaks/indentation), especially the wrapped `PASSWORD` description line.

**Dependencies**
- Depends on `groupmod` CLI option parser behavior and its stderr/help formatter.
- Depends on test harness comparison mode (likely exact or near-exact text match).
- Potentially affected by locale/i18n settings if output is translated.

**Integration role**
- Part of Shadow’s grouptools test suite; acts as an expected-output artifact for regression detection in CLI UX and option parsing.
- Guards against accidental changes to invalid-option handling and advertised supported flags.

**Risks**
- Brittle against benign text changes (wording, spacing, wrapping, option order).
- Can fail across versions/build configs if option set differs.
- Locale-sensitive output could cause false negatives if tests are not forced to `C` locale.

**Study notes**
- Cross-check with the corresponding test driver/script in `37_groupmod_invalid_option` to confirm whether matching is strict.
- If modifying `groupmod` help text/options, update this fixture intentionally and document why.
- Verify whether long-option list is generated dynamically or hardcoded; this affects maintenance expectations.

