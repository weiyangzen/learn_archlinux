# Research: sources/base-system/shadow/tests/cktools/pwck/25_pwck_usage_invalid_option/data/pwck.err

Source group: `group-005006-1a3b97953be9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/pwck/25_pwck_usage_invalid_option/data/pwck.err`

### Purpose
Expected stderr fixture for a `pwck` negative test case where an unsupported CLI flag (`-Z`) is passed. It validates that the tool emits both an invalid-option error and full usage/help text.

### Important symbols / configuration
- `pwck: invalid option -- 'Z'`: primary error signature under test.
- `Usage: pwck [options] [passwd [shadow]]`: expected usage synopsis.
- Option list included in output:
  - `-h, --help`
  - `-q, --quiet`
  - `-r, --read-only`
  - `-R, --root CHROOT_DIR`
  - `-s, --sort`
- Filename and directory naming (`25_pwck_usage_invalid_option`) imply this is test vector data for case 25.

### Dependencies
- Depends on `pwck` binary behavior and its option parser (likely `getopt`-style handling).
- Consumed by test harness comparison logic (string/line match against stderr).
- Implicitly tied to current help text formatting in the tested `shadow` build.

### Integration role
- Acts as golden output for regression testing CLI UX/diagnostics.
- Protects command-line contract: invalid-option handling plus discoverable usage guidance.
- Helps detect unintended changes in supported options or help formatting.

### Risks
- Fragile to wording/format changes (whitespace, line wraps, punctuation) even when behavior is functionally correct.
- Locale/i18n differences could break strict text matching if tests are not locale-pinned.
- Option-set evolution in `pwck` can invalidate fixture and require synchronized updates.

### Study notes
- This fixture encodes both error and help text in one expectation; tests likely assert full stderr, not just exit code.
- Good candidate to confirm whether harness uses exact match vs normalized match (important for maintenance burden).
- If future failures occur, first check `pwck --help` output drift and locale/environment settings.

