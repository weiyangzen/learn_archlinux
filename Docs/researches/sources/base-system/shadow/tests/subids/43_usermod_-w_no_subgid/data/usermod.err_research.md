# Research: sources/base-system/shadow/tests/subids/43_usermod_-w_no_subgid/data/usermod.err

Source group: `group-007149-b3eba423e3fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/43_usermod_-w_no_subgid/data/usermod.err`

### Purpose
This file is the expected stderr output fixture for a Shadow test case where `usermod` is run with `-w`/`-W` while `/etc/subgid` is missing.

### Important symbols / configuration
- Error text:
  - `usermod: /etc/subgid does not exist, you cannot use the flags -w or -W`
- Key flags referenced: `-w`, `-W`
- Key required resource: `/etc/subgid`

### Dependencies
- Depends on `usermod` runtime validation behavior.
- Depends on test environment state where `/etc/subgid` is absent.
- Implicitly tied to subid/subgid feature support in Shadow.

### Integration role
- Acts as a golden output file in the test suite.
- Verifies correct guardrail messaging when invalid flag usage occurs due to missing system file.
- Helps prevent regressions in CLI validation and user-facing diagnostics.

### Risks
- Exact-string coupling: minor wording, punctuation, or path-format changes in `usermod` can break the test even if behavior is still correct.
- Locale risk: if stderr is localized, this fixture may fail unless tests force a stable locale.
- Environment drift: if `/etc/subgid` is unexpectedly present, scenario assumptions break.

### Study notes
- This fixture indicates `-w`/`-W` are hard-gated by existence of `/etc/subgid`.
- For related tests, check whether there is a parallel fixture for `/etc/subuid` and other subid-related flags to understand symmetry and coverage breadth.

