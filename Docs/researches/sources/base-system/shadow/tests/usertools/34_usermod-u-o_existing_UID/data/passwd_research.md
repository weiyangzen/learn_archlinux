# Research: sources/base-system/shadow/tests/usertools/34_usermod-u-o_existing_UID/data/passwd

Source group: `group-007445-589a0035d0f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/34_usermod-u-o_existing_UID/data/passwd`

**Purpose**
- Test fixture for a `shadow` usertools scenario focused on `usermod -u -o` (set UID with non-unique UID allowed).
- Provides a controlled `/etc/passwd`-style input state for the test case.

**Important symbols / configuration**
- Standard passwd fields are used: `name:passwd:uid:gid:gecos:home:shell`.
- Key test-relevant entries:
  - `foo:x:1001:1000::/home/foo:/bin/false`
  - `foo2:x:1001:1001::/home/foo2:/bin/false`
- Both `foo` and `foo2` already share UID `1001`, which is the critical non-unique UID condition.
- Includes many system accounts (`root`, `daemon`, `nobody`, etc.) to emulate realistic baseline account tables.

**Dependencies**
- Consumed by the shadow test harness for this test directory (`34_usermod-u-o_existing_UID`).
- Semantics depend on Linux passwd parsing and `usermod` behavior around duplicate UIDs with `-o`.

**Integration role**
- Acts as deterministic input data for regression/behavior testing.
- Validates account-modification logic in a realistic but static passwd database snapshot.

**Risks / edge considerations**
- Duplicate UID presence is intentional; accidental “cleanup” by contributors could invalidate test intent.
- Fixture assumes parser/tool behavior compatible with classic passwd format and account naming.
- If upstream `usermod` expectations change, this fixture may still parse but no longer represent the intended behavioral edge.

**Study notes**
- Compare with sibling expected-output or command scripts in the same test case to confirm whether this is pre-state or assertion-state.
- Track how the test distinguishes “duplicate UID allowed with `-o`” vs. rejection without `-o`.
- Useful as a minimal reference for non-unique UID scenarios in account-management testing.

