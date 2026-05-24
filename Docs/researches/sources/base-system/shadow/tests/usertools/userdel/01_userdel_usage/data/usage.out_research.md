# Research: sources/base-system/shadow/tests/usertools/userdel/01_userdel_usage/data/usage.out

Source group: `group-007980-7f1855eebbc3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/01_userdel_usage/data/usage.out`

**Purpose**
- Golden-output fixture for a Shadow test case validating `userdel --help`/usage text.
- Ensures CLI contract (syntax + option descriptions) stays stable.

**Important Symbols / Configuration**
- Command synopsis: `Usage: userdel [options] LOGIN`
- Documented options:
  - `-f, --force`: force file removal even when not owned by target user.
  - `-h, --help`: print help and exit.
  - `-r, --remove`: remove home directory and mail spool.
  - `-R, --root CHROOT_DIR`: chroot target directory.
  - `-Z, --selinux-user`: remove SELinux user mapping.

**Dependencies**
- Tied to `userdel` binary behavior/output formatting in Shadow’s usertools.
- SELinux-related line depends on build/runtime feature exposure in the tested binary.
- Used by test harness comparing expected vs actual stdout/stderr text.

**Integration Role**
- Acts as regression guard for user-facing help text in `tests/usertools/userdel/01_userdel_usage`.
- Supports packaging/distribution confidence that documented flags are present and correctly described.

**Risks**
- Brittle to harmless wording/spacing/wrapping changes (false negatives).
- Locale differences could break exact-string comparisons if test environment is not forced to `C`/English.
- Feature-gated options (e.g., SELinux) may differ across build configs, causing mismatch.

**Study Notes**
- Treat as interface-spec fixture, not implementation logic.
- When updating CLI text intentionally, update this file alongside the test expectation.
- Prefer normalization strategy (or strict locale pinning) in harness to reduce non-functional failures.

