# Research: sources/base-system/shadow/tests/split_groups/06_useradd_split_group_already_split_GID_differ/data/useradd.err

Source group: `group-006926-d6add8f4ffa1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/split_groups/06_useradd_split_group_already_split_GID_differ/data/useradd.err`

**Purpose**
- Golden stderr fixture for a `shadow` test case about `useradd` behavior when a group (`foo`) appears multiple times in `/etc/group` with conflicting split-group state (`already_split_GID_differ` from filename).

**Important symbols / configuration cues**
- Literal diagnostics:
  - `Multiple entries named 'foo' in /etc/group. Please fix this with pwck or grpck.`
  - `useradd: failed to prepare the new /etc/group entry 'foo'`
- Key entities: group name `foo`, file `/etc/group`, repair tools `pwck` and `grpck`, command `useradd`.

**Dependencies**
- Test harness must capture and compare `stderr` exactly (or near-exactly).
- Depends on `useradd` emitting this message format for this failure mode.
- Implicit dependency on English locale if match is strict text-based.

**Integration role**
- Acts as expected error output in the split-groups test suite, validating that `useradd` refuses unsafe group-file state and surfaces remediation guidance.

**Risks**
- Brittle to upstream wording/punctuation changes in `shadow` diagnostics.
- Locale/i18n differences can break strict fixtures.
- If tool suggestions (`pwck`/`grpck`) or path formatting change, test may fail without behavioral regression.

**Study notes**
- Pair this fixture with the corresponding test driver/input files in the same case directory to confirm exact comparison mode (full-string vs pattern).
- Check nearby cases to map the matrix of split-group error conditions and message variants.

