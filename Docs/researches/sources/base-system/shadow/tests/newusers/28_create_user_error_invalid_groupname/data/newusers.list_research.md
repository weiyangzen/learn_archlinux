# Research: sources/base-system/shadow/tests/newusers/28_create_user_error_invalid_groupname/data/newusers.list

Source group: `group-006703-5990a65149f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/28_create_user_error_invalid_groupname/data/newusers.err`

**Purpose**
- Expected stderr fixture for a `newusers` negative test where group creation must fail due to an invalid group name.

**Important symbols / configuration**
- `invalid group name 'f o o'`: validates name parser rejects whitespace in group names.
- `line 1: can't create group`: ties failure back to first input record.
- `error detected, changes ignored`: asserts transactional/rollback behavior (no partial account/group changes).

**Dependencies**
- Depends on exact or near-exact stderr formatting from the `newusers` implementation in Shadow.
- Consumed by test harness comparison logic (likely golden-file/assert output matching).

**Integration role**
- Acts as oracle output for test case `28_create_user_error_invalid_groupname`, ensuring input validation and failure semantics remain stable.

**Risks**
- Brittle against message wording/localization changes.
- If upstream error text changes, test may fail despite correct behavior.

**Study notes**
- Confirms three behaviors in one fixture: validation failure, line attribution, and global abort.


### FILE: `sources/base-system/shadow/tests/newusers/28_create_user_error_invalid_groupname/data/newusers.list`

**Purpose**
- Input fixture for `newusers` containing a malformed primary group field to trigger the failure path.

**Important symbols / configuration**
- Record: `foo:fooPass::f o o:User Foo - Gecos Field::/bin/sh`
- Colon-separated `newusers` fields are used; key malformed field is group name `f o o` (contains spaces).
- Other fields (`foo`, `fooPass`, GECOS, shell `/bin/sh`) are valid-looking and isolate the test to group-name validation.

**Dependencies**
- Parsed by `newusers` according to its list-file format.
- Coupled to test harness expecting this input to emit `newusers.err` and perform no changes.

**Integration role**
- Drives deterministic reproduction of “invalid group name” behavior in Shadow test suite regression coverage.

**Risks**
- If parser rules evolve to normalize/allow spaces (unlikely), test intent breaks.
- Plaintext password-like token (`fooPass`) is fixture-only but should remain non-production.

**Study notes**
- Good minimal negative case: a single malformed token in an otherwise plausible user spec.

