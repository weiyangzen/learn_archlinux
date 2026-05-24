# Research: sources/base-system/shadow/tests/convtools/01/data/1/passwd

Source group: `group-005030-bc19b2ff7831`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/01/data/1/group`

- **Purpose**
  - Test fixture for Unix group database input (`/etc/group`-style) used by `shadow` convtools tests.
  - Provides a realistic baseline of system groups plus a few non-default/custom entries.

- **Important symbols / configuration**
  - Format: `group_name:password_field:GID:user_list`.
  - Mostly `*` in password field (non-usable group password), with a few `x` entries (`crontab`, `Debian-exim`, `myuser`) to exercise alternate marker handling.
  - Includes standard low GIDs (`root:0`, `daemon:1`, etc.), service groups, and high/custom IDs:
    - `nogroup:65534`
    - `myuser:424242`
  - No explicit member lists in this fixture (all trailing fields empty).

- **Dependencies**
  - Paired with the corresponding `passwd` fixture in the same dataset.
  - Parsed by convtools/test utilities expecting POSIX group-file semantics.

- **Integration role**
  - Supplies group-side identity data for conversion/parsing tests, including system + custom identity edge coverage (very high GID, mixed password markers).

- **Risks / edge cases**
  - `x` vs `*` in group password field may trigger different parser branches.
  - Presence of very high numeric IDs can expose integer/range assumptions.
  - Missing member lists means tests here do not cover supplementary-members parsing.

- **Study notes**
  - Compare GID alignment with `passwd` primary GIDs to understand expected join behavior.
  - Useful as a “mostly Debian-like” baseline with small synthetic perturbations (`myuser`).


## FILE: `sources/base-system/shadow/tests/convtools/01/data/1/passwd`

- **Purpose**
  - Test fixture for Unix account database input (`/etc/passwd`-style) in convtools tests.

- **Important symbols / configuration**
  - Format: `login:password_field:UID:GID:GECOS:home:shell`.
  - Mixed password markers to exercise authentication-state parsing:
    - Hashes for `root`, `myuser` (`$1$...`, MD5-crypt style).
    - `*` for many system/service accounts.
    - `!` for locked account (`Debian-exim`).
    - Empty password field for `testsuite`.
  - Includes standard system identities and custom high IDs:
    - `myuser` UID/GID `424242`
    - `testsuite` UID/GID `424243`
  - Shell diversity for behavior checks (`/bin/bash`, `/bin/sh`, `/bin/false`, `/bin/sync`).

- **Dependencies**
  - Intended to be consumed together with sibling `group` fixture.
  - Relies on parsers honoring classic colon-separated passwd semantics.

- **Integration role**
  - Acts as account-side input for conversion tests, validating handling of system/service users, locked/disabled states, and custom user records.

- **Risks / edge cases**
  - Empty password field (`testsuite`) can reveal permissive/strict parsing differences.
  - `testsuite` primary GID `424243` has no matching group in provided `group` file, useful for mismatch handling but risky if tests assume strict referential integrity.
  - High UID/GID values can expose boundary or type assumptions.
  - Different shells/home patterns may affect downstream validation logic.

- **Study notes**
  - Cross-check with group fixture for intentional consistency/inconsistency cases (`myuser` matches, `testsuite` does not).
  - Password field variety appears designed to test state mapping more than real authentication behavior.

