# Research: sources/base-system/shadow/tests/failures/useradd/14_username_rename_subuid_failure/data/useradd.err

Source group: `group-005518-1034e8027906`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/14_username_rename_subuid_failure/data/group`

**Purpose**
- Fixture `/etc/group` snapshot for a negative `useradd` test (`username_rename_subuid_failure`), providing baseline group state before the simulated failure.

**Important symbols / configuration**
- Standard system groups plus test-specific `foo:x:1000:`.
- `foo` group GID `1000` aligns with `foo` user primary GID in `passwd`.
- `nogroup:x:65534:` and other canonical Debian-like defaults suggest realism-focused fixture data.

**Dependencies**
- Must stay consistent with `gshadow` group names.
- Tied to `passwd` via user primary GIDs (notably `foo:1000`).

**Integration role**
- Loaded by test harness as input files under `data/` to emulate `/etc/group` during `useradd` execution.

**Risks**
- Any mismatch with `gshadow`/`passwd` can cause unrelated failures, masking the intended `/etc/subuid` rename failure path.

**Study notes**
- This file is not the failing artifact; it establishes a coherent baseline so the test isolates subuid write/rename error handling.

---

## FILE: `sources/base-system/shadow/tests/failures/useradd/14_username_rename_subuid_failure/data/gshadow`

**Purpose**
- Fixture `/etc/gshadow` companion to `group`, ensuring shadow-group metadata is present during the failure scenario.

**Important symbols / configuration**
- One entry per group, including `foo:!::`.
- Mostly `*` for locked/no-password group entries; some use `x` (`crontab`, `Debian-exim`), reflecting varied real-world states.

**Dependencies**
- Name-level 1:1 correspondence expected with `group`.
- Used together by shadow utilities when validating/writing group databases.

**Integration role**
- Prevents group-shadow file absence/inconsistency from interfering with the test’s target failure (subuid rename).

**Risks**
- Divergence from `group` entries can trigger separate validation errors and invalidate failure attribution.

**Study notes**
- The `foo` locked marker (`!`) is consistent with a non-login-oriented test account pattern.

---

## FILE: `sources/base-system/shadow/tests/failures/useradd/14_username_rename_subuid_failure/data/passwd`

**Purpose**
- Fixture `/etc/passwd` state used as account database input for the `useradd` failure test.

**Important symbols / configuration**
- Test account: `foo:x:1000:1000::/tmp/foo:/bin/foobar`.
- Includes common system users and Debian service users (`Debian-exim`).
- `foo` shell `/bin/foobar` and home `/tmp/foo` indicate synthetic test data rather than a production-valid login profile.

**Dependencies**
- `foo` UID/GID must align with `group` (`foo` group GID 1000).
- Username `foo` must align with `shadow` entry.

**Integration role**
- Baseline account DB to test behavior when `useradd` attempts operations that eventually fail on `/etc/subuid` write finalization.

**Risks**
- Nonstandard shell path may fail in contexts that validate shells, though typically harmless for this focused failure test.
- UID/GID collisions would introduce unrelated failures.

**Study notes**
- Presence of pre-existing `foo` suggests the scenario may involve rename/update flows rather than simple fresh-account creation.

---

## FILE: `sources/base-system/shadow/tests/failures/useradd/14_username_rename_subuid_failure/data/shadow`

**Purpose**
- Fixture `/etc/shadow` corresponding to `passwd`, including password-aging fields for deterministic account metadata.

**Important symbols / configuration**
- `foo:!:@TODAY@:0:99999:7:12:13849:`
- `@TODAY@` placeholder indicates test-time substitution for current day count.
- Most system users use `*`; `Debian-exim` and `foo` use `!` (locked).

**Dependencies**
- Must include same usernames as `passwd` (especially `foo`).
- Placeholder replacement depends on test harness preprocessing.

**Integration role**
- Ensures password database is valid while exercising failure path in a different subsystem (`/etc/subuid` rename/write).

**Risks**
- If `@TODAY@` substitution is skipped/broken, parsing or assertions may fail for the wrong reason.
- Aging-field drift can create fragile date-dependent expectations.

**Study notes**
- Date tokenization here is a strong hint this test suite prioritizes reproducibility across run dates.

---

## FILE: `sources/base-system/shadow/tests/failures/useradd/14_username_rename_subuid_failure/data/useradd.err`

**Purpose**
- Expected stderr output fixture for this negative test case.

**Important symbols / configuration**
- Key lines:
  - `rename FAILURE /etc/subuid+ /etc/subuid`
  - `useradd: failure while writing changes to /etc/subuid`
- Confirms failure occurs at temp-file-to-final rename stage (`/etc/subuid+` -> `/etc/subuid`).

**Dependencies**
- Coupled to exact useradd error messaging and operation ordering.
- Dependent on test harness comparing stderr (likely exact or pattern match).

**Integration role**
- Primary assertion artifact proving the intended failure path was hit.

**Risks**
- Message text is brittle across upstream wording/localization changes.
- If underlying failure mechanism changes (e.g., different syscall stage), this fixture may fail despite acceptable behavior.

**Study notes**
- Error demonstrates atomic-write pattern: write temp file, then rename; failure is during commit phase, not initial generation.

