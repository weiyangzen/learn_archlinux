# Research: sources/base-system/shadow/tests/cktools/01/data/run2.err

Source group: `group-004829-0887b6d31f85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/01/data/group`
- **Purpose:** Fixture for `/etc/group`-style input used by `cktools/01` tests.
- **Important symbols/config:** Standard `name:x:GID:members` records; includes system groups (`root`, `daemon`, `sudo`, etc.), high-ID `nogroup:65534`, and service group `Debian-exim:102`.
- **Dependencies:** Must align with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Baseline group database consumed by account consistency checks (likely `pwck`/related checker in this test set).
- **Risks:** Any name/GID mismatch with `passwd` can trigger “no group” diagnostics; sparse member lists may hide secondary-group issues.
- **Study notes:** Presence of `users:x:100` matters because `run2.out` reports `test` missing group `10002`, implying test injects/reads an extra passwd entry beyond this static fixture.

### `sources/base-system/shadow/tests/cktools/01/data/gshadow`
- **Purpose:** Fixture for `/etc/gshadow`-style secure group metadata.
- **Important symbols/config:** Format `group:passwd:admins:members`; mostly `*` (locked/no group password), with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** Group name set should mirror `group`; check tools often require one-to-one group/gshadow entries.
- **Integration role:** Validates secure-group consistency alongside `group`.
- **Risks:** Divergence from `group` can cause checker prompts/fixes; `x` vs `*` semantics may affect expected output in strict tests.
- **Study notes:** Empty admin/member fields across all lines simplify this case to structural consistency checks.

### `sources/base-system/shadow/tests/cktools/01/data/passwd`
- **Purpose:** Fixture for `/etc/passwd` account records under test.
- **Important symbols/config:** `name:x:UID:GID:gecos:home:shell`; system/service users plus `nobody` and `Debian-exim` (`/bin/false` shell).
- **Dependencies:**  
  - GIDs should exist in `group`.  
  - Usernames should exist in `shadow`.  
  - Home paths are validated against filesystem (as seen in `run2.out`).
- **Integration role:** Primary account list checked for structural and referential integrity.
- **Risks:** Nonexistent home directories intentionally trigger warnings; missing `shadow` counterpart for any passwd user triggers interactive remediation path.
- **Study notes:** No explicit `test` user here, so `run2.out` likely reflects an augmented runtime input for negative testing.

### `sources/base-system/shadow/tests/cktools/01/data/run2.err`
- **Purpose:** Captured stderr for test run #2.
- **Important symbols/config:** Empty file.
- **Dependencies:** Paired with `run2.out` to assert channel-specific output behavior.
- **Integration role:** Confirms tool emits diagnostics to stdout (or none to stderr) for this scenario.
- **Risks:** If upstream tool changes stream routing, this fixture will fail despite same message text.
- **Study notes:** Empty stderr is part of expected contract for this test case.

### `sources/base-system/shadow/tests/cktools/01/data/run2.out`
- **Purpose:** Golden stdout output for run #2 of checker tool.
- **Important symbols/config:**  
  - Directory-missing warnings for multiple users (`lp`, `news`, `uucp`, etc.).  
  - Referential error: `user 'test': no group 10002`.  
  - Shadow mismatch flow: “no matching password file entry in /etc/shadow”, prompt answered `No`, then `pwck: no changes`.
- **Dependencies:** Derived from combined `passwd`/`group`/`shadow` inputs and test harness response to interactive prompt.
- **Integration role:** Assertion target ensuring deterministic diagnostics and “no modification” behavior.
- **Risks:** Output is brittle to wording, ordering, i18n, or prompt formatting changes in `pwck`.
- **Study notes:** Strongly indicates harness simulates interactive input (`No`) and checks that refusal preserves files.

### `sources/base-system/shadow/tests/cktools/01/data/shadow`
- **Purpose:** Fixture for `/etc/shadow` secure password/account-aging data.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; mostly locked `*`, one hashed root password, `Debian-exim:!` locked account.
- **Dependencies:** Username set should correspond to `passwd`.
- **Integration role:** Used by consistency checker to detect missing or extra shadow entries and potential repair prompts.
- **Risks:** Any passwd/shadow divergence triggers interactive fix path; aging fields are uniform and may mask edge cases in date/expiry validation.
- **Study notes:** Inclusion of real-looking root hash suggests fixture realism, but test focus here appears consistency/reporting, not auth correctness.

