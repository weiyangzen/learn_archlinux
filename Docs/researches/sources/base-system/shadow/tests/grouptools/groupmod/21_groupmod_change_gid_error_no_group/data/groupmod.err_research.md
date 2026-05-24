# Research: sources/base-system/shadow/tests/grouptools/groupmod/21_groupmod_change_gid_error_no_group/data/groupmod.err

Source group: `group-006243-e7c4327ef5f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/21_groupmod_change_gid_error_no_group/data/groupmod.err`

**Purpose**
- Captures expected `groupmod` usage/help output for an error path where required positional argument `GROUP` is missing.
- Used as a golden stderr fixture in the Shadow test suite.

**Important symbols / configuration surfaced**
- Command form: `groupmod [options] GROUP`
- Options documented in output:
  - `-g, --gid GID`
  - `-n, --new-name NEW_GROUP`
  - `-o, --non-unique`
  - `-p, --password PASSWORD`
  - `-R, --root CHROOT_DIR`
  - `-h, --help`
- Implies test sensitivity to exact wording/formatting of CLI help text.

**Dependencies**
- Runtime behavior of `groupmod` binary from Shadow (`grouptools`).
- Test harness that compares produced stderr to this fixture.

**Integration role**
- Acts as assertion data for scenario `21_groupmod_change_gid_error_no_group`.
- Verifies UX/CLI contract for invalid invocation (no target group provided), not account database mutation behavior.

**Risks**
- Brittle against upstream/help-text formatting changes (spacing, wrapping, wording).
- Locale-dependent output could break test if environment is not pinned to a fixed locale.
- Minor option-description edits in `groupmod` can cause false negatives.

**Study notes**
- This file validates interface-level error messaging rather than functional state changes.
- When debugging failures, compare locale, Shadow version, and terminal wrapping/line-break expectations first.

