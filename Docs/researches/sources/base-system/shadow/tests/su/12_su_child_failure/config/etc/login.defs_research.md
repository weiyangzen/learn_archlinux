# Research: sources/base-system/shadow/tests/su/12_su_child_failure/config/etc/login.defs

Source group: `group-006973-3d2d9f488fb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/su/12_su_child_failure/config/etc/group`
- **Purpose**: Group database fixture for the `su` test environment.
- **Important symbols/config**: Standard Debian-like system groups plus `myuser:x:424242:`.  
- **Dependencies**: Must align with `passwd` GIDs and `gshadow` group names.
- **Integration role**: Provides deterministic group resolution during test runs (likely in a sandbox/chroot fixture under `config/etc`).
- **Risks**: `testsuite` user in `passwd` uses GID `424243`, but no matching group appears here; that mismatch can change supplementary group behavior and may be intentional for failure-path coverage.
- **Study notes**: Confirm whether the test expects missing primary-group metadata as part of the child-failure scenario.

### `sources/base-system/shadow/tests/su/12_su_child_failure/config/etc/gshadow`
- **Purpose**: Shadowed group-password/admin/member metadata for the same fixture groups.
- **Important symbols/config**: Most entries use `*` (disabled group password), while some use `x`; includes `myuser:x::`.
- **Dependencies**: Should mirror group names in `group`; consumed by shadow tools and possibly `su`/PAM stack indirectly.
- **Integration role**: Keeps group security metadata present so test behavior matches systems with `/etc/gshadow`.
- **Risks**: Any divergence from `group` can cause lookup inconsistencies; here names appear aligned, but `testsuite` still has no corresponding group/gshadow entry.
- **Study notes**: If debugging, verify whether group-password handling is relevant or only presence/consistency matters.

### `sources/base-system/shadow/tests/su/12_su_child_failure/config/etc/login.defs`
- **Purpose**: Global shadow/login policy fixture used by `su` and related tools.
- **Important symbols/config**:
  - `ENV_SUPATH`, `ENV_PATH` define command paths.
  - `SYSLOG_SU_ENAB no`, `SULOG_FILE /var/log/sulog` control `su` logging mode.
  - `SU_NAME su` affects process display name on `su -`.
  - `TTYGROUP tty`, `TTYPERM 0600` set tty ownership defaults.
  - Many legacy options explicitly marked PAM-obsoleted.
- **Dependencies**: Interacts with `su` implementation and PAM config expectations; many settings are fallback/legacy in PAM systems.
- **Integration role**: Stabilizes policy-sensitive behavior in tests so environment/path/logging assumptions are explicit.
- **Risks**: Test may depend on legacy `login.defs` semantics that differ when PAM overrides are active; can cause host-vs-fixture behavior drift.
- **Study notes**: For child-failure diagnosis, inspect whether environment setup and logging branches in `su` read these keys.

### `sources/base-system/shadow/tests/su/12_su_child_failure/config/etc/passwd`
- **Purpose**: User account fixture for UID/GID/home/shell resolution.
- **Important symbols/config**:
  - `root` and typical service accounts.
  - `myuser:x:424242:424242::/home:/bin/bash`
  - `testsuite::424243:424243::/home:/bin/bash` (empty password field, custom UID/GID).
- **Dependencies**: Must coordinate with `shadow` for password data and `group` for GID mapping.
- **Integration role**: Defines actor accounts likely used by the `su` test scenario (`testsuite` and `myuser` stand out as test-specific principals).
- **Risks**: `testsuite` has no password marker `x` and appears absent from `shadow`; this is a deliberate edge-condition candidate but can produce behavior differences across auth configs.
- **Study notes**: Check test harness to see whether `testsuite` is expected to authenticate, execute `su`, or trigger a controlled failure path.

### `sources/base-system/shadow/tests/su/12_su_child_failure/config/etc/shadow`
- **Purpose**: Password hashes and aging policy fixture for shadow-aware auth.
- **Important symbols/config**:
  - `root` and `myuser` have MD5-style hashes (`$1$...`).
  - Most service users are locked with `*`; `Debian-exim` locked with `!`.
  - No `testsuite` entry.
- **Dependencies**: Consumed with `passwd`; absence/presence of entries affects auth path selection and account validity checks.
- **Integration role**: Enables deterministic authentication states (valid hash, locked account, missing shadow record) for `su` test behavior.
- **Risks**: Missing `testsuite` shadow record plus passwd empty field is a high-signal edge case; may intentionally provoke failure handling. Hash format is legacy/insecure (fine for fixtures, risky outside tests).
- **Study notes**: Trace code paths in `su`/PAM for “user exists in passwd but not in shadow” and account-lock semantics (`*` vs `!`) since these often alter failure mode timing (pre-auth vs child exec stage).

