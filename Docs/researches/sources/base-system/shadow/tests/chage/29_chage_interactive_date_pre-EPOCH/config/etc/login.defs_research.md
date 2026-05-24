# Research: sources/base-system/shadow/tests/chage/29_chage_interactive_date_pre-EPOCH/config/etc/login.defs

Source group: `group-004633-740075011bb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose**: Group database fixture for the `chage` interactive pre-EPOCH test environment.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) with stable low GIDs.
  - Test-relevant custom group: `foo:x:1000:`.
  - `nogroup:x:65534:` present for compatibility with Debian-style defaults.
- **Dependencies**:
  - Must align with `passwd` primary/supplementary GIDs.
  - Parsed with `gshadow` as the secure companion file.
- **Integration role**:
  - Provides predictable group resolution when `chage` and related shadow tools read account metadata.
- **Risks**:
  - Mismatch with `passwd`/`gshadow` can cause account/group lookup errors in tests.
- **Study notes**:
  - No explicit membership lists in most entries, so behavior relies mainly on primary GID mappings from `passwd`.

## `config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group`.
- **Important symbols/config**:
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x` placeholder.
  - `foo:*::` matches the custom group in `group`.
- **Dependencies**:
  - Entry names should match `group` one-to-one.
- **Integration role**:
  - Supports tools expecting both `group` and `gshadow` consistency.
- **Risks**:
  - Divergence from `group` can trigger parser or consistency warnings/failures.
- **Study notes**:
  - This file is mostly structural in this test; no admin/member lists are populated.

## `config/etc/login.defs`
- **Purpose**: Global shadow/login policy fixture influencing defaults and policy parsing.
- **Important symbols/config**:
  - Password-aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - UID/GID ranges: `UID_MIN 1000`, `GID_MIN 100`.
  - Login behaviors: `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`, `DEFAULT_HOME yes`.
  - Paths: `ENV_SUPATH`, `ENV_PATH`; tty controls `TTYGROUP tty`, `TTYPERM 0600`.
- **Dependencies**:
  - Consumed by shadow utilities (`chage`, `useradd`, `login`-related tooling), though many options are PAM-obsoleted.
- **Integration role**:
  - Establishes deterministic baseline defaults so interactive `chage` behavior is testable without host-system leakage.
- **Risks**:
  - If test expectations assume different distro defaults, subtle behavior drift can occur.
- **Study notes**:
  - Comments explicitly mark many keys as PAM-obsoleted; useful for identifying which knobs should not affect modern flows.

## `config/etc/passwd`
- **Purpose**: Account identity fixture for system and test users.
- **Important symbols/config**:
  - Standard system/service accounts plus `Debian-exim`.
  - Test users `myuser1`..`myuser7` with UIDs `424242`..`424248`; shared GID `424242` except `myuser1` primary group same as UID.
  - Shells mostly `/bin/bash` for test users.
- **Dependencies**:
  - Must match usernames in `shadow`; GIDs should be resolvable via `group`.
- **Integration role**:
  - Defines principals targeted by `chage` interactive operations.
- **Risks**:
  - High UID/GID values may be intentional edge-case data; missing group `424242` in provided `group` may be tolerated in test harness but is a potential consistency gap.
- **Study notes**:
  - The `myuser*` sequence likely maps to scenario variants validated through corresponding `shadow` aging fields.

## `config/etc/shadow`
- **Purpose**: Password and aging-policy fixture; core data for `chage` behavior validation.
- **Important symbols/config**:
  - Field format: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - `myuser1` baseline: `12991:0:99999:7:::`.
  - Variant users encode edge aging states:
    - `myuser2`: non-default `min/max/warn` (`1:99996:5`).
    - `myuser3`/`myuser4`: `expire` set to `0` and `1`.
    - `myuser5`/`myuser6`/`myuser7`: `inactive` set to `0` or `1`, with empty/filled `expire`.
- **Dependencies**:
  - Username alignment with `passwd`.
  - `chage` reads/writes these numeric date/day fields directly.
- **Integration role**:
  - Primary fixture for interactive date handling, especially boundary semantics around day `0/1` (critical for pre-EPOCH interpretation tests).
- **Risks**:
  - Ambiguity between “unset” and explicit `0`/`1` can cause regressions in interactive parsing/formatting.
  - Uses weak/legacy hash format (`$1$` MD5) typical for fixtures, not production-safe.
- **Study notes**:
  - This file is the highest-value artifact for understanding test intent; compare each `myuser*` delta rather than reading entries independently.

