# Research: sources/base-system/shadow/tests/usertools/usermod/32_usermod_usage-m_without-d/data/usage.out

Source group: `group-008141-ad5be452c057`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/32_usermod_usage-m_without-d/data/usage.out`

### Purpose
Golden-output fixture for a `shadow` test case validating `usermod` CLI argument rules: `-m` (`--move-home`) must not be used unless `-d` (`--home`) is also provided.

### Important symbols / configuration
- Leading diagnostic string:
  - `usermod: -m flag is only allowed with the -d flag`
- Followed by full `Usage: usermod [options] LOGIN` help text.
- Option list encodes expected flags supported by the tested build, including long options and descriptions (e.g., `--add-subuids`, `--selinux-user`).

### Dependencies
- Depends on `usermod` help/error formatting emitted by the built `shadow` binary.
- Implicitly depends on:
  - exact wording/punctuation,
  - option ordering,
  - line wrapping/indentation,
  - enabled feature set at build time (e.g., SELinux/subid options).

### Integration role
- Used by the test harness as an expected output snapshot (`usage.out`) for this specific negative-argument scenario.
- Ensures CLI validation behavior and user-facing error message remain stable when regression-testing `usermod`.

### Risks
- Brittle to harmless upstream changes:
  - text tweaks,
  - wrapping width differences,
  - option ordering changes,
  - feature-conditional options.
- Locale sensitivity if tests are not forced to `C` locale.
- Can fail across distro/toolchain variants even if behavior is functionally correct.

### Study notes
- This fixture confirms both semantic validation (`-m` requires `-d`) and UX consistency (error + usage shown).
- If failures occur, first check whether behavior changed or only output formatting/help content changed.
- For more robust tests, consider matching key lines/tokens rather than entire help block where appropriate.

