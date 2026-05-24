# Research: sources/base-system/shadow/tests/grouptools/groupadd/16_groupadd_existing_group/data/groupadd.err

Source group: `group-006073-9e2b6db905ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/16_groupadd_existing_group/data/groupadd.err`

**Purpose**
- Golden expected stderr output for the `groupadd` test case where creation is attempted for an already existing group (`foo`).

**Important Symbols / Configuration**
- Literal diagnostic string: `groupadd: group 'foo' already exists`
- Group name under test: `foo`
- Implies this fixture is matched exactly (or near-exactly) by the test harness.

**Dependencies**
- Depends on `groupadd` message behavior from the Shadow suite build/runtime.
- Depends on locale/message stability (if tests are not forcing a fixed locale, wording differences could matter).

**Integration Role**
- Acts as a regression oracle in test `16_groupadd_existing_group`, validating correct user-facing failure reporting for duplicate group creation attempts.

**Risks**
- Fragile against upstream wording/punctuation changes.
- Potential locale-induced failures if stderr is translated.
- Distribution patches to `groupadd` messages could break fixture matching.

**Study Notes**
- Confirm how the harness compares stderr (exact byte match vs normalized).
- Check whether tests pin `LC_ALL=C` to stabilize diagnostics.
- Pair with the corresponding command/exit-status fixture to ensure semantic + textual validation.

