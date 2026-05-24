# Research: sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/data/gshadow

Source group: `group-007257-a5e4efda1e54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/data/group`
- **Purpose:** Group database fixture for this negative test case; provides baseline group names/GIDs so account parsing can proceed while `subuid` is intentionally malformed.
- **Important symbols/config:** Standard system groups plus `foo:x:1000:`; includes `nogroup:x:65534:` and service groups (`Debian-exim`, `www-data`, etc.).
- **Dependencies:** Paired with `gshadow` for group security metadata; indirectly referenced by `passwd` primary GIDs.
- **Integration role:** Ensures failures observed in this case are attributable to subordinate-ID data, not missing group records.
- **Risks:** Minor cross-file inconsistency is possible (e.g., users/groups present in one file but not all), which can obscure root-cause if test assertions are broad.
- **Study notes:** This file itself appears valid and conventional; it acts as control data.

### `sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/data/gshadow`
- **Purpose:** Secure group-shadow fixture matching `group` entries for parser completeness.
- **Important symbols/config:** Most entries use `*` (locked/no password); `crontab` and `Debian-exim` use `x`; `foo:!::` marks locked group password.
- **Dependencies:** Must align by group name with `group`.
- **Integration role:** Supports full NSS-style account file set so subid-validation logic is isolated.
- **Risks:** If group/gshadow alignment is required strictly by test harness, any mismatch can trigger unrelated failures.
- **Study notes:** No malformed structure visible; intended as stable background fixture.

### `sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/data/passwd`
- **Purpose:** User account fixture used alongside subid data.
- **Important symbols/config:** Contains root/system users, `nobody`, `Debian-exim`, and target user `foo:x:1000:1000::/tmp/foo:/bin/foobar`.
- **Dependencies:** GIDs refer to `group`; password state/details continue in `shadow`.
- **Integration role:** Provides identities (`root`, `foo`) referenced by `subuid`/`subgid`.
- **Risks:** `foo` shell `/bin/foobar` is likely nonstandard; if any test step accidentally executes shells, behavior could diverge.
- **Study notes:** Presence of both `root` and `foo` mirrors entries in subordinate-ID files, enabling owner-specific parsing checks.

### `sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/data/shadow`
- **Purpose:** Shadow-password fixture for accounts in `passwd`.
- **Important symbols/config:** Standard locked entries (`*`/`!`), and `foo:!:@TODAY@:0:99999:7:12:13849:` uses `@TODAY@` placeholder.
- **Dependencies:** Must map usernames from `passwd`; likely preprocessed by test harness to replace `@TODAY@`.
- **Integration role:** Keeps account metadata complete while subid parser behavior is exercised.
- **Risks:** If placeholder substitution is skipped/broken, tests may fail before reaching subid validation.
- **Study notes:** `@TODAY@` is the most test-specific token here and indicates templated fixture handling.

### `sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/data/subgid`
- **Purpose:** Subordinate GID mapping fixture, apparently valid in this case.
- **Important symbols/config:**  
  - `root:100000:599990001` (very large count)  
  - `foo:600090001:10000`
- **Dependencies:** Usernames should exist in `passwd` (`root`, `foo`).
- **Integration role:** Acts as contrast/control while `subuid` contains invalid records.
- **Risks:** Extremely large range count may stress integer bounds in some parsers; could become an unintended secondary failure source.
- **Study notes:** Good candidate to verify whether the test targets only `subuid` robustness versus generic subid overflow handling.

### `sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/data/subuid`
- **Purpose:** Core negative fixture for this test case (`70_invalid_subuid_file4`), intentionally containing malformed subordinate UID entries.
- **Important symbols/config:**  
  - Valid-looking: `root:200000:10000`, `foo:100000:10000`  
  - Invalid numeric token: `root:100000:10000a`  
  - Invalid start token: `root:100000a:10000`  
  - Invalid negative count: `root:100000:-1`  
  - Invalid negative start: `root:-1:10000`
- **Dependencies:** Usernames tie to `passwd`; parser likely expects strict unsigned numeric fields.
- **Integration role:** Drives failure-path assertions for subuid file parsing/validation.
- **Risks:** Mixed valid+invalid lines can reveal parser policy ambiguity (fail-fast vs skip-bad-line), so assertions must explicitly define expected behavior.
- **Study notes:** This fixture is specifically useful for lexical and sign validation (`a` suffixes, negative values) in subuid readers.

