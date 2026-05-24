# Research: sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/data/newusers.list

Source group: `group-006778-19c5479a5c1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/data/newusers.err`

**Purpose**
- Expected stderr/usage output fixture for a `newusers` invocation in test case `45_create_user_encrypt_rounds_3000`.
- Captures the validation error when `-s` (`--sha-rounds`) is used without `-c` (`--crypt-method`).

**Important symbols/configuration**
- Error line: `newusers: -s flag is only allowed with the -c flag`.
- Usage/options shown:
  - `-c, --crypt-method` (`NONE DES MD5 SHA256 SHA512`)
  - `-r, --system`
  - `-s, --sha-rounds` (only meaningful for SHA* crypt algorithms)

**Dependencies**
- Depends on exact CLI text behavior of `newusers` binary (from shadow suite).
- Consumed by the test harness as a golden output file for stderr comparison.

**Integration role**
- Verifies argument constraint enforcement: SHA rounds must be tied to explicit crypt method selection.
- Helps prevent regressions in command-line parsing and error messaging.

**Risks**
- Brittle against harmless wording/formatting changes in usage text.
- Locale or version-specific output differences could cause false negatives if tests expect exact string match.

**Study notes**
- This fixture indicates policy: `--sha-rounds` is not standalone; it is gated by `--crypt-method`.
- Useful anchor for understanding how the test suite validates CLI contract, not account creation behavior itself.

---

## FILE: `sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/data/newusers.list`

**Purpose**
- Input fixture for `newusers`; provides one account record used by the same test case.

**Important symbols/configuration**
- Single record:
  - `foo:fooPass:::User Foo - Gecos Field::/bin/sh`
- Fields imply:
  - username `foo`
  - password token `fooPass`
  - GECOS/comment `User Foo - Gecos Field`
  - shell `/bin/sh`
  - several intermediate fields intentionally empty (`:::` / `::`)

**Dependencies**
- Parsed by `newusers` according to its colon-delimited input format.
- Paired with the test invocation/options defined outside this file.

**Integration role**
- Supplies deterministic user payload while the test focuses on encryption-round option handling.
- Serves as baseline data so CLI-option validation can be tested with realistic input present.

**Risks**
- If field-order assumptions differ across versions, interpretation could shift.
- Plain password token in fixture is intentional for test input but should remain confined to test data.

**Study notes**
- The presence of valid-looking user data alongside an expected CLI error suggests this test targets option validation precedence (argument checks before processing input records).

