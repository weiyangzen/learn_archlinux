# Research: sources/base-system/shadow/tests/usertools/usermod/30_usermod_usage-a_without-G/data/usage.out

Source group: `group-008133-8cdea313fbd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/30_usermod_usage-a_without-G/data/usage.out`

### Purpose
Captured expected CLI output for a `usermod` negative-usage test: invoking `-a/--append` without `-G/--groups` must fail and print the specific validation error plus full usage text.

### Important Symbols / Configuration
- Error contract:
  - `usermod: -a flag is only allowed with the -G flag`
- Usage signature:
  - `Usage: usermod [options] LOGIN`
- Option surface documented here includes account fields (`-c`, `-d`, `-e`, `-f`), group/UID controls (`-g`, `-G`, `-a`, `-u`, `-o`), auth state (`-L`, `-U`, `-p`), namespace/subid ops (`-v/-V/-w/-W`), chroot (`-R`), SELinux mapping (`-Z`), etc.
- This file is effectively a golden output fixture; whitespace/line wrapping is part of expected behavior.

### Dependencies
- Depends on `usermod` binary help/error formatting staying stable enough for test matching.
- Indirect dependency on option set compiled into the tested `shadow` build (including SELinux/subid feature flags if enabled in build/test environment).

### Integration Role
- Used by the test case `30_usermod_usage-a_without-G` to verify argument validation and user-facing diagnostics.
- Acts as a regression guard for CLI UX and argument parser semantics (`-a` requires `-G`).

### Risks
- Fragile against benign text changes (wording, spacing, wrapping, added/removed options), causing false negatives.
- Feature-conditional options in help output can differ across build configs/distributions, reducing portability if strict full-output comparison is used.
- Localization differences could break matching if locale is not forced.

### Study Notes
- Key behavioral invariant: `--append` is not meaningful standalone; parser enforces coupling with supplementary groups list.
- When reviewing failing tests here, first check:
  - locale (`LC_ALL=C` expectations),
  - build-time feature toggles affecting help text,
  - whether matcher expects exact/full output vs substring patterns for the primary error line.

