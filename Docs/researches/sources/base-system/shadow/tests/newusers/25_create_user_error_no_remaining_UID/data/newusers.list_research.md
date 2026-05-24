# Research: sources/base-system/shadow/tests/newusers/25_create_user_error_no_remaining_UID/data/newusers.list

Source group: `group-006694-e7dc50e25e83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/25_create_user_error_no_remaining_UID/data/newusers.err`

### Purpose
Defines the expected stderr output for a `newusers` negative test where UID allocation is exhausted.

### Important symbols / configuration
- `Can't get unique UID (no more available UIDs)`: primary failure condition.
- `line 3: can't create user`: indicates failure occurred while processing the 3rd input entry.
- `error detected, changes ignored`: confirms transactional/rollback behavior expectation.

### Dependencies
- Consumed by the test harness as a golden error-output fixture.
- Implicitly depends on `newusers` message text stability (or compatible matching logic).

### Integration role
- Validates error-path semantics in `newusers` when no UID can be assigned.
- Cross-checks behavior against the paired input fixture (`newusers.list`).

### Risks
- Brittle against localization or wording changes in `newusers` diagnostics.
- Line-number dependency (`line 3`) can break if input fixture ordering changes.

### Study notes
- This fixture encodes both *root cause* and *rollback guarantee*, which is key for safety behavior.
- If tests are flaky across environments, check locale and exact stderr matching mode.

---

## FILE: `sources/base-system/shadow/tests/newusers/25_create_user_error_no_remaining_UID/data/newusers.list`

### Purpose
Provides `newusers` batch input entries for the “no remaining UID” failure scenario.

### Important symbols / configuration
Each line uses colon-separated `newusers` fields; observed pattern:
- `login:password:::gecos::shell`
- Entries:
  - `foo1:foo1Pass:::User Foo - Gecos Field::/bin/sh`
  - `foo2:foo2Pass:::User Foo - Gecos Field::/bin/sh`
  - `foo3:foo3Pass:::User Foo - Gecos Field::/bin/sh`
- UID/GID/home fields are left empty, forcing automatic allocation/default handling.

### Dependencies
- Parsed by `newusers` in test execution.
- Coupled to test environment setup that constrains UID space to trigger exhaustion.

### Integration role
- Drives sequential creation attempts so the third record is expected to fail, matching `newusers.err`.
- Helps verify that partial success is not committed when a later record fails.

### Risks
- Plaintext password-like values are test data, but still sensitive-looking; avoid reuse elsewhere.
- Assumes deterministic processing order and allocator behavior.
- Changes to default shell policy or field parsing rules could alter outcomes.

### Study notes
- Empty UID/GID fields are the core mechanism to exercise allocator failure.
- Three records are intentional: enough to hit boundary and assert rollback on a late failure.

