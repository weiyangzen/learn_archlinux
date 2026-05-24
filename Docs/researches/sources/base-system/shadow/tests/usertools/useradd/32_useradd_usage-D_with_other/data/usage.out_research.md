# Research: sources/base-system/shadow/tests/usertools/useradd/32_useradd_usage-D_with_other/data/usage.out

Source group: `group-007824-5b54029d6784`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/32_useradd_usage-D_with_other/data/usage.out`

### Purpose
Golden-output fixture for a `useradd` test case focused on `-D` (“defaults”) usage behavior. It records the expected usage/help text when `useradd` is invoked in the tested invalid/edge combination context (“`-D` with other …”, per directory name).

### Important symbols / configuration surfaced
- Command forms explicitly shown:
  - `useradd [options] LOGIN`
  - `useradd -D`
  - `useradd -D [options]`
- Key option under test context:
  - `-D, --defaults` (print/change default `useradd` configuration)
- Full option matrix included (home/group/shell/uid/system/chroot/login.defs override, etc.), including:
  - `-K KEY=VALUE` (`/etc/login.defs` override)
  - `-R CHROOT_DIR`
  - `-Z --selinux-user` (SELinux mapping)

### Dependencies
- Depends on `shadow` project `useradd` CLI output format and wording.
- Implicitly depends on build-time feature set (e.g., SELinux option presence).
- Likely consumed by a test harness doing exact/near-exact text comparison.

### Integration role
Acts as a baseline contract for CLI UX: validates that usage text and accepted invocation forms remain stable for this scenario, preventing regressions in argument parsing/help behavior around `-D`.

### Risks
- High brittleness to upstream wording, spacing, wrapping, or option-order changes.
- Locale sensitivity if tests are not forced to `C` locale.
- Feature-flag variance (SELinux-enabled vs disabled builds) can cause false failures.

### Study notes
- Directory naming suggests this fixture is tied to a negative/mixed-argument case for `-D`; inspect the sibling test driver/assert script to confirm whether comparison is exact and whether stderr/stdout channel matters.
- If maintaining tests across distros, verify normalization strategy (locale, line-wrap, conditional options).

