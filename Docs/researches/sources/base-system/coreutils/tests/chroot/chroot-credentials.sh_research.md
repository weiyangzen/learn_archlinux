# Research: sources/base-system/coreutils/tests/chroot/chroot-credentials.sh

Source group: `group-001176-edb9ad8bead9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/chroot/chroot-credentials.sh`

- **Purpose**
  - Validates `chroot` credential-switching semantics: `--userspec`, `--groups`, UID/GID lookup behavior, supplemental group handling, and failure codes for invalid identity specs.
- **Important symbols/config**
  - `require_root_`: whole script assumes privileged execution.
  - `EXIT_CANCELED=125`: expected status for internal argument/credential setup failures.
  - `HAVE_SETGROUPS` inferred from `"$CONFIG_HEADER"` to gate supplemental-group-sensitive checks.
  - Identity fixtures from test harness: `NON_ROOT_USERNAME`, `NON_ROOT_UID`, `NON_ROOT_GID`, and `root=$(id -nu 0)`.
  - `num_sort()` normalizes `id -G` output for order-insensitive comparisons.
- **Dependencies**
  - Test framework from `tests/init.sh`: `path_prepend_`, `print_ver_`, `require_root_`, `returns_`, `compare`, `skip_`, `Exit`.
  - Runtime tools: `chroot`, `id`, `whoami`, `groups`, `grep`, `tr`, `sort`.
- **Integration role**
  - Acts as behavioral regression coverage for `chroot(1)` identity transitions, including name vs numeric resolution and explicit supplemental group control.
  - Confirms specific edge semantics: trailing `:`, `+UID/+GID` no-name-service mode, empty `--groups`, extraneous commas, and non-cumulative repeated `--groups`.
- **Risks / fragility**
  - Environment-sensitive: NSS/userdb content, group ordering, and whether unknown `+UID` is accepted by local `id`.
  - Root-only path can hide failures in unprivileged CI tiers.
  - Some assertions only check command success (not exact values) for arbitrary numeric IDs, so misconfiguration could pass weakly.
- **Study notes**
  - The `+` prefix in `--userspec` is explicitly used to avoid name lookups.
  - Unknown numeric user without explicit groups is expected to fail (`125`) because group set cannot be inferred.
  - Invalid `--groups` inputs must emit no stdout and fail with internal-failure status.

---

### `sources/base-system/coreutils/tests/chroot/chroot-fail.sh`

- **Purpose**
  - Verifies exact exit-status behavior for `chroot` internal failures and command-execution failures, plus `--skip-chdir` semantics.
- **Important symbols/config**
  - `returns_ 125` for parser/internal failures (missing arg, bad option, unsupported setup).
  - `can_chroot_root` branch records whether `chroot / true` is allowed on current platform.
  - Expected statuses when command runs: propagated exit (`2`), invalid command (`126`), missing command (`127`).
  - Hard-coded stderr contract for `--skip-chdir` with non-`/` NEWROOT.
- **Dependencies**
  - `tests/init.sh` helpers: `path_prepend_`, `print_ver_`, `returns_`, `compare`, `framework_failure_`, `Exit`.
  - Runtime tools: `chroot`, `pwd`, `env`, `sh`, `ln`, `cat`.
- **Integration role**
  - Guards user-visible contract of `chroot` exit codes and option validation.
  - Regression check for historical bug where `chroot NEWROOT cmd` did not properly `chdir("/")` before executing `cmd`.
- **Risks / fragility**
  - Platform-dependent ability for non-root `chroot("/")` leads to split execution path; some checks may be skipped.
  - Error-message text comparison is strict and can break on wording/locale changes.
  - Symlink/path canonicalization behavior (`/`, `/.`, `/../`, `isroot -> /`) may vary in unusual environments.
- **Study notes**
  - Script distinguishes internal `chroot` failure (`125`) from child-command failures (`2/126/127`).
  - `--skip-chdir` is only legal when NEWROOT is effectively old `/`; otherwise must fail with the documented diagnostic.

