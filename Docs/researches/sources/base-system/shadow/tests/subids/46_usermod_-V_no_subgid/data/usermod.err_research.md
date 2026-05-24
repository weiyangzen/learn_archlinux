# Research: sources/base-system/shadow/tests/subids/46_usermod_-V_no_subgid/data/usermod.err

Source group: `group-007161-17ae9d99b503`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/46_usermod_-V_no_subgid/data/usermod.err`

**Purpose**
- Golden stderr fixture for a `shadow` test case validating `usermod` behavior when subordinate UID/GID mapping support files are missing and `-v`/`-V` flags are used.

**Important symbols / configuration**
- Exact expected message:
  - `usermod: /etc/subuid does not exist, you cannot use the flags -v or -V`
- Key hardcoded elements in output:
  - Path: `/etc/subuid`
  - Flags: `-v`, `-V`

**Dependencies**
- Runtime behavior of `usermod` in `shadow`.
- Test harness logic that compares actual stderr to this fixture (likely exact string match).

**Integration role**
- Acts as an assertion artifact in `tests/subids/46_usermod_-V_no_subgid`, ensuring CLI error handling and messaging are stable for this failure mode.

**Risks**
- Brittle to wording changes, punctuation changes, or localization (i18n) if tests require exact match.
- Assumes `/etc/subuid` is the checked missing file for this scenario; implementation changes could invalidate fixture.

**Study notes**
- Cross-check sibling files in the same test case (expected exit code/stdout/test driver) to confirm full contract.
- Confirm whether the test environment explicitly removes or masks `/etc/subuid` versus relying on ambient system state.

