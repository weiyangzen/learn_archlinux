# Research: sources/base-system/shadow/tests/failures/usermod/12_usermod_change_uid_passwd_unlock_passwd_failure/config/etc/login.defs

Source group: `group-005629-3df14ee9f462`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Group database fixture for a `shadow` failure test around `usermod` (`change_uid + passwd unlock` path). Provides deterministic GID mappings and supplemental-group context.
- **Important symbols/configuration**:
  - Standard system groups (`root`, `daemon`, etc.) plus test-relevant regular group `foo:x:1000:`.
  - `users:x:100:` and `nogroup:x:65534:` establish common baseline ranges.
  - Empty member lists across entries keep group-membership effects minimal.
- **Dependencies**:
  - Must stay consistent with `passwd` primary GIDs (`foo` user has GID `1000`, matching `foo` group).
  - Paired with `gshadow` entries for group security metadata.
- **Integration role**:
  - Used by `usermod`/NSS lookups during UID-change workflows to verify account/group coherence while passwd-state operations fail.
- **Risks**:
  - If `foo` GID diverges from `passwd`, test may fail for wrong reason (identity mismatch vs intended passwd-unlock failure).
  - Missing corresponding `gshadow` entry can trigger unrelated parser/consistency failures.
- **Study notes**:
  - Focus on whether test logic depends on supplemental membership; here it likely does not (all member lists empty).

### `config/etc/gshadow`
- **Purpose**: Secure group database companion fixture to `group`; ensures group-shadow consistency during failure-path testing.
- **Important symbols/configuration**:
  - Most entries use `*` (no usable group password).
  - `crontab` and `Debian-exim` use `x` in password field (distinct sentinel style vs `*`).
  - `foo:*::` exists, matching `group` and supporting test user/group completeness.
- **Dependencies**:
  - One-to-one name alignment with `group` is required by shadow tools.
- **Integration role**:
  - Prevents false negatives from group-shadow validation while test targets `usermod` passwd unlock behavior.
- **Risks**:
  - Inconsistent password sentinels (`*` vs `x`) could matter if test or parser asserts exact lock semantics.
- **Study notes**:
  - Verify whether harness checks strict textual equality or only structural validity.

### `config/etc/login.defs`
- **Purpose**: Global shadow-suite policy fixture; provides default behavior knobs for account tools (`useradd/usermod/userdel/login`).
- **Important symbols/configuration**:
  - `UID_MIN 1000`, `UID_MAX 60000`; `GID_MIN 100`, `GID_MAX 60000`.
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - `USERGROUPS_ENAB yes`, `MAIL_DIR /var/mail`, login/logging toggles.
- **Dependencies**:
  - Read by shadow utilities during account modification; may influence defaults even in failure scenarios.
- **Integration role**:
  - Stabilizes environment so failure under test comes from passwd unlock step, not missing/default config behavior.
- **Risks**:
  - Broad config file includes many unrelated options; if parser behavior changes, tests can break outside target scenario.
  - Some options are marked obsolete/PAM-handled; warnings could affect strict test harnesses.
- **Study notes**:
  - For this case, most relevant are UID/GID bounds and account-management defaults; PAM-obsoleted keys are likely noise unless warnings are asserted.

### `config/etc/passwd`
- **Purpose**: Primary account database fixture containing system users plus test user `foo`.
- **Important symbols/configuration**:
  - `foo:x:1000:1000:::/bin/false` (non-login shell, empty gecos/home).
  - `Debian-exim:x:102:102::/var/spool/exim4:/bin/false` and standard system accounts.
  - Root and system UID/GID baselines present for realistic environment.
- **Dependencies**:
  - `foo` UID/GID ties to `group` (`foo:1000`) and `shadow` (`foo:!...`).
- **Integration role**:
  - `usermod` target identity source; UID change operation updates this file while related passwd-lock/unlock behavior hits `shadow`.
- **Risks**:
  - Sparse `foo` fields (`:::`) may trigger edge-case handling in some parsers.
  - Nonexistent/empty home for `foo` can surface unrelated warnings if tooling validates home paths.
- **Study notes**:
  - Confirm test assertions isolate UID-change and password-unlock outcomes, not shell/home validation.

### `config/etc/shadow`
- **Purpose**: Secure password/account-aging fixture; central to unlock-failure behavior in this test.
- **Important symbols/configuration**:
  - `foo:!:12977:0:99999:7:::` and `Debian-exim:!:` indicate locked passwords (`!` prefix/sentinel).
  - Most system users use `*` (non-login/no password auth).
  - Root has a hash (`$1$...`) and standard aging fields.
- **Dependencies**:
  - Username alignment with `passwd` is mandatory; aging fields should remain parseable by shadow tools.
- **Integration role**:
  - `usermod` passwd unlock path likely edits `foo` password field from locked form; this fixture sets precondition for forced failure case.
- **Risks**:
  - Lock marker semantics (`!` vs `*`) are tool-specific; mismatch with expected unlock logic can shift failure reason.
  - Any malformed aging columns would cause early parse failure, masking intended unlock-failure path.
- **Study notes**:
  - Key check: whether test expects rollback/atomicity when UID change and passwd unlock are combined and unlock step fails.

