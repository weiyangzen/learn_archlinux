# Research: sources/base-system/shadow/tests/failures/chage/04_chage_openRO_shadow_failure/data/chage.err

Source group: `group-005183-c1853cf101fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/chage/04_chage_openRO_shadow_failure/data/chage.err`

**Purpose**
- Golden stderr fixture for a negative `chage` test case where opening `/etc/shadow` fails.
- Confirms user-facing failure behavior is emitted as expected.

**Important symbols / configuration**
- `open FAILURE /etc/shadow 0 ...`: harness-injected failure trace (likely from syscall-fault wrapper).
- `chage: cannot open /etc/shadow`: expected `chage` error message.
- Hardcoded target path: `/etc/shadow`.

**Dependencies**
- Consumed by the `shadow` test framework under `tests/failures/chage/...`.
- Depends on deterministic stderr matching and test harness fault injection behavior.

**Integration role**
- Acts as expected output for regression checking of error handling in `chage` when shadow file access fails.
- Verifies both low-level failure trigger visibility and high-level CLI error text.

**Risks**
- Fragile to message wording changes (upstream text edits, localization, libc/toolchain differences).
- The `0` value in the failure trace may be environment/harness-specific; strict matching can cause false failures across setups.
- Hardcoded `/etc/shadow` path may reduce portability if test environments virtualize paths.

**Study notes**
- Treat this file as output contract, not logic.
- When related tests fail, compare against actual stderr for:
  1. localization drift,
  2. harness trace format drift,
  3. `chage` error text changes.

