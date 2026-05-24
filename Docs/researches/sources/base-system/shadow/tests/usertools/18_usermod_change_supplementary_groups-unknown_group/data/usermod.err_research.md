# Research: sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group/data/usermod.err

Source group: `group-007381-f70c1537b7f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group/data/usermod.err`

**Purpose**
- Captures the expected stderr output for a Shadow `usermod` test case where a supplementary group (`damon`) is referenced but does not exist.

**Important Symbols / Configuration**
- Literal error string: `usermod: group 'damon' does not exist`
- Group token under test: `damon` (intentionally unknown).
- Implies test harness compares exact or near-exact stderr content.

**Dependencies**
- Produced by `usermod` binary behavior (Shadow suite).
- Depends on locale/message formatting assumptions if matching is strict.
- Coupled to the corresponding test scenario directory (`18_usermod_change_supplementary_groups-unknown_group`).

**Integration Role**
- Acts as a golden output fixture for negative-path validation.
- Verifies that invalid supplementary-group input is rejected with a clear diagnostic.

**Risks**
- Fragile against wording/punctuation changes in upstream `usermod` messages.
- Potential locale sensitivity if tests are not forced to `C` locale.
- Username/groupname hardcoding (`damon`) could obscure intent if not documented in paired test input.

**Study Notes**
- Confirm whether harness uses exact string diff vs regex/substring.
- Check if test setup enforces deterministic locale (`LC_ALL=C`).
- Review sibling fixtures to understand consistency of error-message assertions across `usermod` negative tests.

