# Research: sources/base-system/shadow/tests/usertools/useradd/57_useradd_usage-D_not_first_option/data/usage.out

Source group: `group-007924-1d58f3bd679c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/usertools/useradd/57_useradd_usage-D_not_first_option/data/usage.out](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/57_useradd_usage-D_not_first_option/data/usage.out)

- **Purpose**
  - Golden expected `useradd` help/usage text for a test case focused on `-D` (defaults mode), including when `-D` is not the first option (inferred from directory name).

- **Important symbols/configuration captured**
  - Usage forms:
    - `useradd [options] LOGIN`
    - `useradd -D`
    - `useradd -D [options]`
  - Full option surface for this build, including account fields (`-u/-g/-G/-d/-s`), account lifecycle (`-e/-f`), home/group behavior (`-m/-M/-U/-N`), config override (`-K`), chroot (`-R`), and SELinux mapping (`-Z`).

- **Dependencies**
  - `shadow`’s `useradd` CLI help generator and option parser.
  - Test harness that compares command output to this fixture.
  - Build-time feature set (e.g., SELinux support affects presence of `-Z`).

- **Integration role**
  - Acts as a regression oracle: if help text or option ordering changes, this fixture mismatch flags behavior/API drift in CLI UX.

- **Risks**
  - High brittleness: formatting, spacing, wrapping, or wording changes can fail tests without functional regressions.
  - Feature-conditional options (like `-Z`) may cause cross-environment instability.
  - Localization would break exact English-string comparisons unless locale is pinned.

- **Study notes**
  - Confirm whether the test enforces exact byte-for-byte match vs normalized comparison.
  - Check neighboring test script for locale setup (`LC_ALL=C`) and whether stdout/stderr stream is fixed.
  - If updating `useradd` options, update this fixture in lockstep with docs/manpage expectations.

