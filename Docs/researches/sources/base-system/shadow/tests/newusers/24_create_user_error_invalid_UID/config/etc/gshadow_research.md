# Research: sources/base-system/shadow/tests/newusers/24_create_user_error_invalid_UID/config/etc/gshadow

Source group: `group-006690-5101ef49ff56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/24_create_user_error_invalid_UID/config/etc/group`

**Purpose**
- Baseline `/etc/group` fixture for a `newusers` test case focused on invalid UID handling.
- Provides a realistic pre-existing group database so the test runs against non-empty, distro-like state.

**Important symbols / configuration**
- Standard format: `group_name:x:GID:members`.
- Includes core system groups (`root`, `daemon`, `shadow`, `sudo`, `users`, `nogroup`).
- Key numeric anchors: low system GIDs (`0..102`) and high sentinel `nogroup:65534`.

**Dependencies**
- Must stay consistent with `gshadow` group-name set.
- GIDs should align with primary GIDs referenced by accounts in `passwd`.

**Integration role**
- Input file consumed by test harness/chroot config for `newusers`.
- Helps validate that UID-related failure is isolated from group parsing/allocation issues.

**Risks**
- Drift vs `gshadow` (missing/extra group names) can cause unrelated failures.
- Accidental GID changes may alter expected account/group relationships and mask UID error intent.

**Study notes**
- Compare line-by-line with `gshadow` names first when debugging.
- Treat this as fixture data, not production policy; determinism is more important than completeness.

---

## FILE: `sources/base-system/shadow/tests/newusers/24_create_user_error_invalid_UID/config/etc/gshadow`

**Purpose**
- Companion secure-group fixture matching `/etc/group` for the same invalid-UID `newusers` test.

**Important symbols / configuration**
- Format: `group:password:admins:members`.
- Mostly locked entries (`*`) and a couple explicit `x` (`crontab`, `Debian-exim`), with empty admin/member lists.
- Mirrors group names from `group` file.

**Dependencies**
- Tight 1:1 name correspondence with `/etc/group`.
- Parsed by shadow utilities that expect coherent group + gshadow databases.

**Integration role**
- Ensures `newusers` executes in an environment with both classic and shadow group metadata present.
- Prevents failures due to missing secure-group records.

**Risks**
- Any name mismatch with `/etc/group` can redirect failure cause away from UID validation.
- Non-empty admin/member fields would introduce extra behavior not relevant to this test’s target.

**Study notes**
- When triaging test failures, verify structural validity and exact group-name parity before UID logic.

---

## FILE: `sources/base-system/shadow/tests/newusers/24_create_user_error_invalid_UID/config/etc/passwd`

**Purpose**
- Baseline `/etc/passwd` fixture representing existing accounts before `newusers` input is applied.

**Important symbols / configuration**
- Format: `user:x:UID:GID:gecos:home:shell`.
- Mix of system/service users and `nobody` (`UID/GID 65534`).
- Includes non-login/service shells (`/bin/false`) and standard `/bin/sh` users.

**Dependencies**
- UID/GID values should remain coherent with `/etc/group`.
- Account names must match `/etc/shadow` entries for shadow-aware tools.

**Integration role**
- Defines occupied UID/GID space and account namespace used by the test harness.
- Supports negative-path validation: invalid incoming UID should fail even with valid baseline files.

**Risks**
- Inconsistent user set vs `shadow` can trigger parser/integrity errors unrelated to invalid UID logic.
- Changing sentinel/system IDs can alter collision/range behavior and destabilize expected outcomes.

**Study notes**
- Check user-name parity with `shadow` first.
- Watch especially for boundary IDs (`0`, `102`, `65534`) when reasoning about UID validation behavior.

---

## FILE: `sources/base-system/shadow/tests/newusers/24_create_user_error_invalid_UID/config/etc/shadow`

**Purpose**
- Secure password-aging fixture paired with `passwd` for the invalid-UID `newusers` test scenario.

**Important symbols / configuration**
- Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- Locked/system style entries (`*`, `!`), root with empty hash, common aging values (`0:99999:7`).
- Includes all users listed in `passwd`.

**Dependencies**
- Must maintain exact username alignment with `/etc/passwd`.
- Consumed by shadow/newusers code paths expecting valid shadow syntax.

**Integration role**
- Enables test execution in a realistic shadow-enabled account environment.
- Helps ensure observed failure is tied to UID validation, not missing/invalid shadow metadata.

**Risks**
- Username mismatch or malformed aging fields can produce setup errors that hide the target invalid-UID failure.
- Root empty-password entry is test-fixture specific; accidental policy assumptions are unsafe outside tests.

**Study notes**
- Validate field count/colon structure and account parity during failure analysis.
- Aging values here are mostly scaffolding; primary concern is structural validity for deterministic tests.

