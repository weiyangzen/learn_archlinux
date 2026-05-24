# Research: sources/base-system/shadow/tests/usertools/useradd/04_useradd_usage_2_users/data/usage.out

Source group: `group-007712-a5c63b3b30a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/04_useradd_usage_2_users/data/usage.out`

**Purpose**
- Static expected-help fixture for `useradd` usage output.
- Used by a test case (`04_useradd_usage_2_users`) to verify CLI help/usage text shape and option coverage.

**Important symbols / configuration surfaced**
- Command forms:
  - `useradd [options] LOGIN`
  - `useradd -D`
  - `useradd -D [options]`
- Option set includes account fields (`-c`, `-d`, `-e`, `-f`, `-s`, `-u`), group controls (`-g`, `-G`, `-N`, `-U`), home creation (`-m`, `-M`, `-b`, `-k`), defaults and policy (`-D`, `-K`), system/chroot behavior (`-r`, `-R`), auth metadata (`-p`), uniqueness/logging (`-o`, `-l`), and SELinux mapping (`-Z`).

**Dependencies**
- Implicitly depends on `useradd` help text format from the Shadow toolset build under test.
- Likely coupled to test harness behavior that compares this file to actual output (exact text/whitespace-sensitive in many such tests).

**Integration role**
- Acts as a golden output artifact in CLI regression testing.
- Guards against accidental user-facing option removals/renames/help regressions.

**Risks**
- Brittle to harmless formatting changes (spacing, wrapping, punctuation).
- Locale-dependent output could break comparison if test environment is not fixed to a consistent locale.
- Build-time feature differences (e.g., SELinux support) can change option presence (`-Z`) and cause false failures.

**Study notes**
- This fixture encodes not only flags but expected documentation wording and line-wrap structure.
- If tests fail here, inspect:
  1. feature toggles in build,
  2. locale/environment,
  3. intentional CLI/help updates vs stale fixture.

