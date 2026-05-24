# Research: sources/base-system/shadow/tests/passwd/12_passwd_--maxdays_root/config/etc/gshadow

Source group: `group-006869-4242a494be9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
- Group database fixture for `shadow` test `12_passwd_--maxdays_root`; provides baseline GID/name mapping used when account tools resolve primary/supplementary groups.

**Important symbols / configuration**
- Standard system groups (`root`, `daemon`, `sudo`, `users`, etc.) with fixed numeric GIDs.
- Test-specific regular user group: `foo:x:1000:`.
- Includes distro-flavored service groups (e.g., `Debian-exim:x:102:`) to simulate realistic `/etc/group`.

**Dependencies**
- Must stay consistent with `/etc/passwd` primary GID fields (notably `root`→0, `foo`→1000).
- Paired with `/etc/gshadow` for secure group metadata.

**Integration role**
- Supports deterministic behavior for passwd/shadow test runs by avoiding host-system group variance.
- Ensures user/group lookup calls during `passwd` operations behave as expected.

**Risks**
- UID/GID mismatches against `/etc/passwd` can cause lookup failures or misleading test outcomes.
- Unexpected edits to canonical system GIDs can create non-test-related failures.

**Study notes**
- No member lists are populated; fixture focuses on identity mapping, not supplemental membership logic.

---

## `config/etc/gshadow`
**Purpose**
- Secure group-shadow fixture corresponding to `/etc/group` for the same test scenario.

**Important symbols / configuration**
- Most entries use `*` in password field (group password disabled/locked style).
- `crontab` and `Debian-exim` use `x` instead of `*`, indicating intentional variance in fixture content.
- No explicit administrators/members (`::` empty fields) across entries.

**Dependencies**
- Entry names must align 1:1 with `/etc/group`.
- Consumed by libc/shadow tooling when group security metadata is referenced.

**Integration role**
- Completes the account database set so test environment resembles a real system with both group and gshadow files.

**Risks**
- Name drift versus `/etc/group` can break parser expectations.
- Non-uniform password markers (`*` vs `x`) may affect tests if code assumes one convention.

**Study notes**
- This file appears mostly structural; current test likely does not target group password semantics directly.

---

## `config/etc/passwd`
**Purpose**
- User account fixture for the `passwd --maxdays root` test; defines login shells, homes, UID/GID mapping.

**Important symbols / configuration**
- `root:x:0:0:...:/bin/bash` present and valid.
- Multiple system/service users included for realism.
- Test user `foo:x:1000:1000:::/bin/false` exists and is non-login by shell.
- `nobody` and `Debian-exim` entries model common edge/system accounts.

**Dependencies**
- Primary GIDs must exist in `/etc/group`.
- Password hashes/aging policy are in `/etc/shadow`; `x` placeholder requires shadow lookup.

**Integration role**
- Supplies account identity layer while `passwd` command under test updates aging data in shadow, especially for `root`.

**Risks**
- Missing root or malformed fields would invalidate test preconditions.
- Shell/home anomalies can cause unrelated behavior if tests accidentally invoke login-dependent paths.

**Study notes**
- Presence of both privileged (`root`) and locked service accounts helps ensure parser robustness in mixed account sets.

---

## `config/etc/shadow`
**Purpose**
- Shadow password/aging fixture that is the primary target for `passwd --maxdays root` behavior verification.

**Important symbols / configuration**
- Root entry:  
  - Hash present (`$1$...`, MD5-crypt style).  
  - Aging fields: `lastchg=12991`, `min=0`, `max=99999`, `warn=7`.
- Most system users: locked password `*` with same aging defaults.
- `Debian-exim:!` explicitly locked.
- `foo` has a real hash and same baseline aging policy (`max=99999`).

**Dependencies**
- Username set must align with `/etc/passwd`.
- `passwd` test logic likely reads/writes this file and asserts field changes for `root`.

**Integration role**
- Acts as mutable state for max-days updates; baseline `max=99999` provides known before-value for root.

**Risks**
- If test expects root `max` to change from `99999`, any pre-modified value breaks assertions.
- Hash format assumptions (legacy MD5-crypt) may be incompatible with stricter crypto policy environments, depending on test harness behavior.

**Study notes**
- Aging field positions are critical for assertions; confirm parser/writer preserves delimiters and untouched fields when only `maxdays` is changed.

