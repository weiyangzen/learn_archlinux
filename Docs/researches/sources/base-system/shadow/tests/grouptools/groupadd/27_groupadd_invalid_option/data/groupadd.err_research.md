# Research: sources/base-system/shadow/tests/grouptools/groupadd/27_groupadd_invalid_option/data/groupadd.err

Source group: `group-006116-df7345ecc03c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/groupadd/27_groupadd_invalid_option/data/groupadd.err`

### Purpose
Golden stderr fixture for a `groupadd` negative test case (`invalid_option`).  
It captures expected CLI behavior when an unsupported flag (`--zzinvalid`) is passed.

### Important symbols / configuration
- Error line: `groupadd: unrecognized option '--zzinvalid'`
- Usage header: `Usage: groupadd [options] GROUP`
- Enumerated supported options in help text:
  - `-f/--force`
  - `-g/--gid`
  - `-h/--help`
  - `-K/--key KEY=VALUE`
  - `-o/--non-unique`
  - `-p/--password`
  - `-r/--system`
  - `-R/--root CHROOT_DIR`

### Dependencies
- Depends on exact stderr/help output format of the built `groupadd` binary.
- Test harness likely compares runtime stderr to this file verbatim (inferred from location under `tests/.../data/*.err`).

### Integration role
- Acts as a regression guard for argument parsing and diagnostics.
- Confirms invalid long options are rejected and that usage/help text is shown.

### Risks
- High brittleness to harmless text changes (spacing, wrapping, punctuation, option description wording).
- Locale/i18n changes could break strict comparisons if output is translated.
- Option list drift: adding/removing options in `groupadd` requires fixture updates.

### Study notes
- This file is output-only evidence; no executable logic here.
- If failures occur, check whether parser behavior changed vs. just help text formatting.
- Prefer understanding whether tests use exact match vs normalized match before editing fixture.

