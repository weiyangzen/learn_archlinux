# Research: sources/base-system/shadow/tests/newusers/27_create_user_error_invalid_username/data/newusers.list

Source group: `group-006700-c9569ca9281c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/27_create_user_error_invalid_username/data/newusers.err`

- **Purpose**
  - Golden stderr output for a negative `newusers` test case: input contains an invalid group name, so creation must fail and be rolled back.

- **Important symbols / configuration**
  - Error lines are exact-match test oracle content:
    - `invalid group name 'f o o'`
    - `line 1: can't create group`
    - `error detected, changes ignored`
  - The quoted token `'f o o'` is the key invalid value under test.

- **Dependencies**
  - Consumed by the test harness for `shadow` `newusers` tests (path suggests expected stderr comparison).
  - Depends on deterministic wording from the `newusers` binary for this failure mode.

- **Integration role**
  - Validates parser/validation + transactional behavior (`changes ignored`) in bulk user creation flow.

- **Risks**
  - Brittle against upstream message wording/punctuation changes.
  - Locale/environment differences could break strict stderr matching if tests are not locale-pinned.

- **Study notes**
  - This fixture confirms failure occurs at group creation phase, not later account fields.
  - Useful for understanding rollback guarantees in `newusers` batch processing.

## `sources/base-system/shadow/tests/newusers/27_create_user_error_invalid_username/data/newusers.list`

- **Purpose**
  - Input fixture for the same negative test: one `newusers` record intentionally using an invalid name token.

- **Important symbols / configuration**
  - Record:
    - `f o o:fooPass:::User Foo - Gecos Field::/bin/sh`
  - First field (`f o o`) contains spaces, which triggers invalid-name validation.
  - Other fields are mostly minimal/defaulted (`:::` / `::`) to isolate the username/group-name failure.

- **Dependencies**
  - Parsed by `newusers` according to colon-separated list format.
  - Paired directly with `newusers.err` expected output.

- **Integration role**
  - Drives the failing path for test `27_create_user_error_invalid_username`, ensuring invalid identifiers are rejected before system state is changed.

- **Risks**
  - If parser rules change (e.g., accepted character set), this may stop being invalid.
  - Password/token handling is present but not the test focus; future format changes could unintentionally alter failure point.

- **Study notes**
  - Fixture design appears intentionally minimal to test one validation rule.
  - Good reference case when adding new negative tests for identifier sanitization.

