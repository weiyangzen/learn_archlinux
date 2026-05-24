# Research: sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/data/chpasswd.err

Source group: `group-007696-0e0699b12682`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/data/chpasswd.err`

**Purpose**
- Golden expected stderr output for a negative `chpasswd` test case (`missing new password`).
- Verifies that malformed input on line 2 is detected and that `chpasswd` aborts without applying any changes.

**Important Symbols / Configuration**
- Error text is exact and order-sensitive:
  - `chpasswd: line 2: missing new password`
  - `chpasswd: error detected, changes ignored`
- The `line 2` detail implies test input has at least one valid/processable line before the failing one.

**Dependencies**
- Consumed by the shadow test harness for output comparison (likely exact or near-exact stderr match).
- Coupled to `chpasswd` message wording/format in the tested binary.

**Integration Role**
- Acts as a regression guard for transactional behavior: parse error => no partial password updates.
- Confirms both diagnostics and rollback/ignore semantics are surfaced to users.

**Risks**
- Brittle to minor wording, punctuation, or localization changes in `chpasswd` output.
- If stderr formatting changes upstream, test may fail despite unchanged functional behavior.
- Line-number coupling can break if fixture input structure changes.

**Study Notes**
- This fixture encodes behavior contract, not just logging: “error detected, changes ignored” is the key safety invariant.
- When reviewing related tests, compare how other error fixtures handle line numbering and rollback language consistency.

