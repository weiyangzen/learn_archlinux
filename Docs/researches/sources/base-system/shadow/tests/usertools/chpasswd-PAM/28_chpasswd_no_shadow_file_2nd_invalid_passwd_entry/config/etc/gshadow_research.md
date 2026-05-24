# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/28_chpasswd_no_shadow_file_2nd_invalid_passwd_entry/config/etc/gshadow

Source group: `group-007655-c99a07cf6a2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose:** Baseline group database fixture for the `chpasswd-PAM` test case under `28_chpasswd_no_shadow_file_2nd_invalid_passwd_entry`.
- **Important symbols/configuration:** Standard Debian-like system groups with fixed GIDs (`root:0`, `shadow:42`, `users:100`, `nogroup:65534`), plus service groups like `crontab:101` and `Debian-exim:102`.
- **Dependencies:** Must stay consistent with `etc/passwd` primary GIDs and with `etc/gshadow` group names.
- **Integration role:** Provides NSS/group resolution context while `chpasswd` updates account credentials in the test environment.
- **Risks:** Any mismatch with `passwd`/`gshadow` (missing group names or shifted GIDs) can cause test failures unrelated to password-change logic.
- **Study notes:** Membership lists are empty across entries, indicating this fixture isolates password update behavior rather than supplemental group membership behavior.

## `config/etc/gshadow`
- **Purpose:** Shadowed group-password fixture aligned to `etc/group`.
- **Important symbols/configuration:** Most groups use locked marker `*`; `crontab` and `Debian-exim` use `x` in the password field.
- **Dependencies:** Name-for-name alignment with `etc/group` is required.
- **Integration role:** Supplies group shadow metadata for tools/libs expecting `gshadow` to exist, even if group passwords are not the focus.
- **Risks:** `*` vs `x` variation may influence strict parsers or edge-path handling if a test unexpectedly validates group-password semantics.
- **Study notes:** No admins/members are defined (`::`), so this file is intentionally minimal and mostly structural.

## `config/etc/passwd`
- **Purpose:** Primary account database fixture used by the `chpasswd` PAM test.
- **Important symbols/configuration:** Typical system/service users; key anomaly is `lp:bar:7:7:...` where password field is `bar` (not `x`), unlike most entries. `Debian-exim` shell is `/bin/false`; `nobody` uses UID/GID `65534`.
- **Dependencies:** UID/GID references depend on `etc/group`; password update behavior may depend on whether `etc/shadow` is present/used in the test harness.
- **Integration role:** This is likely the central corruption/edge-condition input for the case (inferred from directory name mentioning invalid passwd entry).
- **Risks:** Nonstandard password token (`bar`) can trigger parser/path differences, making this fixture sensitive to implementation details in `chpasswd` + PAM stack.
- **Study notes:** Verify in the test driver whether `lp` is the targeted invalid entry and whether the scenario removes/ignores `shadow` at runtime despite the fixture file being present.

## `config/etc/shadow`
- **Purpose:** Shadow password-aging fixture corresponding to `etc/passwd`.
- **Important symbols/configuration:** `root` has an MD5-crypt hash (`$1$...`), most others are locked with `*`, `Debian-exim` is disabled with `!`; aging fields mostly `12977/12991:0:99999:7`.
- **Dependencies:** Account names must match `etc/passwd` entries.
- **Integration role:** Provides normal shadow-backed state for comparison/control; test name suggests this may be removed or bypassed in execution to exercise no-shadow behavior.
- **Risks:** If shadow remains active when test expects “no shadow file,” outcomes may differ from intended path and obscure the invalid-passwd-entry assertion.
- **Study notes:** Confirm harness setup steps (copy/remove files, PAM config) to determine whether this file is a baseline artifact or an active input in this specific test case.

