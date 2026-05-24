# Research: sources/base-system/shadow/tests/newusers/23_create_user_error_negative_UID/data/newusers.list

Source group: `group-006688-b860a8649959`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/23_create_user_error_negative_UID/data/newusers.err`

**Purpose**
- Captures the expected stderr output for a negative-UID failure case in the `newusers` test scenario.

**Important symbols / configuration**
- Error lines:
  - `newusers: user '-1' does not exist`
  - `newusers: line 1: can't create user`
  - `newusers: error detected, changes ignored`
- Indicates transactional/rollback behavior (`changes ignored`) when parsing/creation fails.

**Dependencies**
- Coupled to `newusers` CLI message text and ordering.
- Coupled to the input record in the paired `newusers.list` fixture (line 1, UID `-1`).

**Integration role**
- Acts as a golden-output fixture for test `23_create_user_error_negative_UID`.
- Verifies that invalid UID input is rejected and no partial account changes are applied.

**Risks**
- Brittle against upstream wording/localization changes in `newusers` diagnostics.
- If error text changes but behavior is still correct, test may fail spuriously.

**Study notes**
- Useful to confirm both validation failure and atomic failure handling (no side effects).
- The first message wording (`user '-1' does not exist`) is notable for interpretation when mapping parser vs. lookup failure paths.

---

## FILE: `sources/base-system/shadow/tests/newusers/23_create_user_error_negative_UID/data/newusers.list`

**Purpose**
- Provides the input record that triggers the negative-UID error path in `newusers`.

**Important symbols / configuration**
- Single entry:
  - `foo:fooPass:-1::User Foo - Gecos Field::/bin/sh`
- Key field under test: UID is `-1` (invalid for user creation in this context).

**Dependencies**
- Parsed by `newusers` according to its colon-delimited input format.
- Expected stderr is defined in paired `newusers.err`.

**Integration role**
- Minimal repro fixture for test case 23.
- Drives line-specific failure reporting (`line 1`) and rollback assertion in the expected error log.

**Risks**
- Contains plaintext password token (`fooPass`) in test data; acceptable for fixture use but should stay confined to test scope.
- Format-sensitive: any delimiter/field-position drift can change failure mode and invalidate expected output matching.

**Study notes**
- Good canonical example of negative UID validation coverage.
- Single-line fixture keeps failure attribution deterministic and easy to diff.

