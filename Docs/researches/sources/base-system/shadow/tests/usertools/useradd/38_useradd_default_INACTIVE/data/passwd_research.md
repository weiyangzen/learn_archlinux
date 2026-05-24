# Research: sources/base-system/shadow/tests/usertools/useradd/38_useradd_default_INACTIVE/data/passwd

Source group: `group-007848-2e7c96a5e1e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/38_useradd_default_INACTIVE/data/passwd`

**Purpose**
- Static `passwd` fixture for a `useradd` test case focused on default `INACTIVE` handling.
- Provides baseline account database before test execution.

**Important symbols / configuration**
- Standard `/etc/passwd` 7-field format: `name:passwd:uid:gid:gecos:home:shell`.
- Includes many system users plus one normal user: `foo:x:1000:10::/tmp/foo:/bin/foobar`.
- `foo` is likely the target pre-existing account used to validate shadow aging/inactive behavior in the paired fixture.

**Dependencies**
- Consumed by shadow test harness under `tests/usertools/useradd/...`.
- Semantically coupled with sibling `data/shadow`; usernames must match across both files.

**Integration role**
- Emulates `/etc/passwd` state for an isolated test environment (not real host accounts).
- Supports deterministic assertions for `useradd` behavior when default inactive policy is applied.

**Risks**
- If parser assumptions change (shell path validity, UID/GID expectations), fixture may fail for reasons unrelated to inactive logic.
- Any username mismatch vs `shadow` breaks account lookup and invalidates test intent.

**Study notes**
- `foo` has nonstandard shell `/bin/foobar`, useful to confirm test is not shell-validation-centric.
- Presence of Debian-style system accounts suggests fixture is modeled on a Debian-like baseline.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/38_useradd_default_INACTIVE/data/shadow`

**Purpose**
- Companion `/etc/shadow` fixture encoding password-aging and inactivity fields for the same test scenario.
- Captures expected inactive default behavior via explicit field values/placeholders.

**Important symbols / configuration**
- 9-field shadow format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `foo:!:@TODAY@:0:99999:7:42:13849:` is the key line:
  - `!` indicates locked password entry.
  - `@TODAY@` is a test-time substitution token for `lastchg`.
  - `inactive=42` is the critical default-inactive value under test.
  - `expire=13849` adds an absolute expiration date component.
- Most system accounts use `*` and empty inactive/expire fields.

**Dependencies**
- Requires harness token replacement for `@TODAY@`.
- Must align with `passwd` fixture user list, especially `foo`.

**Integration role**
- Acts as expected/seed auth-aging state for user lifecycle checks in `useradd` default INACTIVE test.
- Verifies that created/managed entries carry configured inactivity defaults in shadow metadata.

**Risks**
- Date-sensitive token substitution can cause flaky tests if day calculations differ by timezone or implementation.
- Misinterpretation of inactive vs expire fields could produce false positives/negatives in assertions.

**Study notes**
- This fixture tests policy-level metadata, not password hash algorithms.
- The explicit `inactive=42` strongly indicates test objective: ensure default INACTIVE setting is propagated into new shadow records.

