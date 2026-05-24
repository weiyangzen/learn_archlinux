# Research: sources/base-system/shadow/tests/crypt/login.defs_DES/10_chgpasswd--crypt-method-NONE.test

Source group: `group-005129-fdea0ccc87a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/01_chpasswd.test`
- **Purpose:** Baseline `chpasswd` behavior under the `login.defs_DES` fixture; sets `nobody` password via stdin (`nobody:test`) and validates resulting account databases.
- **Important symbols/configuration:** `set -e`; `save_config`/`change_config`/`restore_config`; failure trap `trap 'log_status ...; restore_config' 0`; command `chpasswd` (no explicit crypt override).
- **Dependencies:** `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`, system tools `chpasswd`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Integration role:** Golden-file regression test confirming default encryption path and full-file side effects after password update.
- **Risks:** Full-file comparisons are brittle to unrelated baseline drift; assumes fixture users/groups (`nobody`) exist and exact ordering/content of `/etc/*` files is controlled.
- **Study notes:** This is the template pattern reused by the rest of the group; useful as control case when method-specific variants fail.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/02_chpasswd--crypt-method-MD5.test`
- **Purpose:** Verifies `chpasswd --crypt-method MD5` writes expected hashes/state.
- **Important symbols/configuration:** Same harness pattern as 01; key option is `--crypt-method MD5`.
- **Dependencies:** Same common scripts and compare utility; requires `chpasswd` support for MD5 selection.
- **Integration role:** Confirms explicit CLI method override behavior (MD5) against DES-oriented login.defs fixture.
- **Risks:** Method availability can vary by build/libcrypt policy; may fail on hardened builds disabling MD5.
- **Study notes:** Compare expected `shadow` artifact with 01 to isolate effect of explicit method override vs default.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/03_chpasswd--crypt-method-DES.test`
- **Purpose:** Verifies explicit `DES` method path for `chpasswd`.
- **Important symbols/configuration:** `chpasswd --crypt-method DES`; same setup/restore/trap flow.
- **Dependencies:** Same harness plus DES support in crypt backend.
- **Integration role:** Checks that CLI-forced DES aligns with this fixture’s intent and expected file snapshots.
- **Risks:** DES may be deprecated/disabled in some environments; failures may indicate policy restrictions rather than parser bugs.
- **Study notes:** Good reference for “expected DES hash format” in user password entries.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/04_chpasswd--crypt-method-NONE.test`
- **Purpose:** Tests `chpasswd` with `--crypt-method NONE`, i.e., no hashing/alternate handling path.
- **Important symbols/configuration:** Key switch `--crypt-method NONE`; same golden-file checks.
- **Dependencies:** Same harness; behavior depends on how shadow tools interpret `NONE`.
- **Integration role:** Exercises edge/security-sensitive mode that may store plaintext or bypass normal hashing pipeline.
- **Risks:** High security sensitivity; behavior may be blocked/altered by downstream patches or policy, causing portability issues.
- **Study notes:** Validate expected `shadow` fixture carefully; this case often diverges most across distro hardening.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/05_chpasswd-e.test`
- **Purpose:** Tests `chpasswd -e` (input treated as already encrypted) using `nobody:test`.
- **Important symbols/configuration:** `-e` flag; otherwise same harness.
- **Dependencies:** Same scripts/tools; semantic dependency on `-e` meaning “do not re-encrypt”.
- **Integration role:** Validates pre-encrypted input path and prevents accidental double-hashing regressions.
- **Risks:** Provided value `test` is not a real hash, so expected behavior is fixture-defined and can look counterintuitive; easy source of misunderstanding.
- **Study notes:** When debugging, distinguish “hashing algorithm failures” from “literal pass-through expected by `-e`”.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/07_chgpasswd.test`
- **Purpose:** Baseline `chgpasswd` path updating group password for `nogroup`.
- **Important symbols/configuration:** `echo nogroup:test | chgpasswd`; same config/log/trap scaffolding.
- **Dependencies:** `chgpasswd` binary, gshadow/group files, same common scripts and compare utility.
- **Integration role:** Group-password analogue of 01; ensures default group password processing and database updates.
- **Risks:** Depends on presence/state of `nogroup`; group password fields are less commonly exercised and may vary across systems.
- **Study notes:** Pair with 08–11 to map CLI option effects for group password handling.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/08_chgpasswd--crypt-method-MD5.test`
- **Purpose:** Verifies `chgpasswd --crypt-method MD5`.
- **Important symbols/configuration:** Core variant is `--crypt-method MD5` on `chgpasswd`.
- **Dependencies:** Same harness and system files; MD5 capability in group-password path.
- **Integration role:** Ensures method override parity between user (`chpasswd`) and group (`chgpasswd`) tooling.
- **Risks:** MD5 support may be policy-disabled; false negatives possible on stricter platforms.
- **Study notes:** Compare `gshadow` expected output against 07 and 09 to validate method-specific hash signatures.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/09_chgpasswd--crypt-method-DES.test`
- **Purpose:** Verifies explicit DES hashing path in `chgpasswd`.
- **Important symbols/configuration:** `chgpasswd --crypt-method DES`; standard harness lifecycle.
- **Dependencies:** Same common scripts, compare utility, DES-enabled crypt backend.
- **Integration role:** Confirms DES behavior for group passwords under DES-focused fixture.
- **Risks:** DES deprecation can make this environment-sensitive; failures may reflect backend policy, not script logic.
- **Study notes:** Useful for confirming DES acceptance in group context separately from user context.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/10_chgpasswd--crypt-method-NONE.test`
- **Purpose:** Tests `chgpasswd --crypt-method NONE` behavior for group passwords.
- **Important symbols/configuration:** `--crypt-method NONE`; full `/etc/*` snapshot comparison.
- **Dependencies:** Same harness; semantics depend on implementation/policy for NONE in group path.
- **Integration role:** Exercises security-edge mode and validates resulting `gshadow`/`group` effects.
- **Risks:** Potentially policy-restricted and distro-divergent; high chance of behavior differences across builds.
- **Study notes:** Inspect fixture expectations to understand whether value is stored verbatim or transformed.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/11_chgpasswd-e.test`
- **Purpose:** Tests `chgpasswd -e` (pre-encrypted input path) for `nogroup`.
- **Important symbols/configuration:** `chgpasswd -e`; harness identical to peers.
- **Dependencies:** Same common scripts and shadow/group data files.
- **Integration role:** Guards non-rehash pass-through path for group password updates.
- **Risks:** Script log text is copy-pasted/misaligned (`"Add a new user"` / `"Create user test1"` despite group operation), which can confuse failure triage.
- **Study notes:** Naming/message inconsistency is non-functional but worth cleanup; functional assertions rely on compare fixtures, not echoed descriptions.

