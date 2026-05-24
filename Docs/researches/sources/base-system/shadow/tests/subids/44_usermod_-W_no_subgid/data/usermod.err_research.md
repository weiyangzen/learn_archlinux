# Research: sources/base-system/shadow/tests/subids/44_usermod_-W_no_subgid/data/usermod.err

Source group: `group-007153-ad69e462357b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/44_usermod_-W_no_subgid/data/usermod.err`

- **Purpose**
  - Expected stderr fixture for a Shadow `usermod` subids test case where `/etc/subgid` is missing and `-w`/`-W` is used.
  - Verifies user-facing validation/error behavior, not functional subgid mutation.

- **Important symbols / configuration**
  - Error text: `usermod: /etc/subgid does not exist, you cannot use the flags -w or -W`
  - Key inputs implied by fixture:
    - Missing file: `/etc/subgid`
    - Flags under test: `-w`, `-W` (subgid-related options)

- **Dependencies**
  - Depends on `usermod` emitting this exact (or near-exact, depending harness) diagnostic.
  - Depends on test environment ensuring `/etc/subgid` is absent for this scenario.

- **Integration role**
  - Acts as golden-output data in the `tests/subids/44_usermod_-W_no_subgid` test.
  - Guards CLI contract for error handling in subid workflows.

- **Risks**
  - **Brittleness risk:** exact-string matching may fail on minor wording/punctuation/localization changes.
  - **Environment risk:** if `/etc/subgid` unexpectedly exists, test intent is invalidated.

- **Study notes**
  - Check harness assertions to see whether matching is strict/full-line or substring-based.
  - Cross-check sibling test cases for `-w`/`-W` success paths and `/etc/subgid` presence handling.

