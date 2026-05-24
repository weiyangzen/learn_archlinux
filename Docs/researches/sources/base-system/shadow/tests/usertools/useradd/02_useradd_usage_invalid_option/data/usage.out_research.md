# Research: sources/base-system/shadow/tests/usertools/useradd/02_useradd_usage_invalid_option/data/usage.out

Source group: `group-007704-75f43a7a391b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/02_useradd_usage_invalid_option/data/usage.out`

**Purpose**
- Golden-output fixture for a `useradd` test case where an invalid option (`--foo`) is passed.
- Verifies CLI error handling plus full usage/help text formatting for this failure mode.

**Important symbols / configuration surfaced**
- Error prefix: `useradd: unrecognized option '--foo'`.
- Usage forms asserted:
  - `useradd [options] LOGIN`
  - `useradd -D`
  - `useradd -D [options]`
- Option catalog included in expected output (notable flags): account metadata (`-c`, `-d`, `-s`), UID/GID/group behavior (`-u`, `-g`, `-G`, `-U`, `-N`, `-o`), defaults override (`-D`, `-K`), home creation policy (`-m`, `-M`, `-b`, `-k`), system/expiry/security (`-r`, `-e`, `-f`, `-Z`), chroot (`-R`), and help (`-h`).

**Dependencies**
- Depends on `useradd` binary’s exact stderr/stdout wording and option list at test runtime.
- Coupled to localization/translation settings (implicitly expects English output).
- Coupled to option availability in the built `shadow` variant (e.g., SELinux-related flag presence).

**Integration role**
- Part of `shadow` usertools test suite under `useradd` usage/error behavior.
- Acts as a regression guard for command-line parser behavior and user-facing help consistency.

**Risks**
- High brittleness to harmless text changes (spacing, wrapping, capitalization, option order).
- Fails if distro patches add/remove options or alter descriptions.
- Locale/environment drift can cause false negatives.

**Study notes**
- Treat this as a strict snapshot test, not semantic behavior verification.
- If failures occur, compare whether break is functional (parser behavior) vs presentation-only (help text churn).
- Consider whether future tests should normalize whitespace or assert key substrings when portability is desired.

