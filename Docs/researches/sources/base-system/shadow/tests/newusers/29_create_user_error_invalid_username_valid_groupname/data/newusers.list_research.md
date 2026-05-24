# Research: sources/base-system/shadow/tests/newusers/29_create_user_error_invalid_username_valid_groupname/data/newusers.list

Source group: `group-006706-9bf30580867a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/29_create_user_error_invalid_username_valid_groupname/data/newusers.err`

**Purpose**
- Expected stderr fixture for a `newusers` negative test where the username is syntactically invalid.

**Important symbols/configuration**
- `invalid user name 'f o o'`: core validation failure.
- `line 1: can't create user`: ties failure to first input record.
- `error detected, changes ignored`: asserts transactional rollback behavior (no partial account changes).

**Dependencies**
- Consumed by the test harness comparing actual `newusers` stderr output against this golden file.
- Depends on `newusers.list` triggering the exact validation path.

**Integration role**
- Verifies that username validation happens before user creation and that `newusers` aborts safely when input is invalid.

**Risks**
- Message-text coupling: small upstream wording/localization changes can break tests even if behavior is correct.
- If stderr normalization is weak in harness, formatting differences may cause false negatives.

**Study notes**
- This fixture checks both error detection and no-change semantics, not just rejection.

---

## FILE: `sources/base-system/shadow/tests/newusers/29_create_user_error_invalid_username_valid_groupname/data/newusers.list`

**Purpose**
- Input fixture for `newusers` containing one malformed account record to trigger failure.

**Important symbols/configuration**
- Record: `f o o:fooPass::foo:User Foo - Gecos Field::/bin/sh`
- Username field includes spaces (`f o o`), which is invalid.
- Group field uses `foo` (a valid-looking group name) to isolate the failure cause to username parsing.
- Empty UID/home fields rely on default behavior paths while still testing validation precedence.

**Dependencies**
- Parsed by `newusers` using colon-delimited account format.
- Paired with `newusers.err` for expected failure output.

**Integration role**
- Serves as the minimal repro input for test case `29_create_user_error_invalid_username_valid_groupname`, validating input sanitation before account provisioning.

**Risks**
- If `newusers` field semantics evolve, this fixture may stop targeting only username validation.
- Plaintext password token in fixture is acceptable for tests but should remain test-only.

**Study notes**
- Good example of targeted negative testing: one invalid primary field, other fields intentionally plausible to avoid ambiguous failure causes.

