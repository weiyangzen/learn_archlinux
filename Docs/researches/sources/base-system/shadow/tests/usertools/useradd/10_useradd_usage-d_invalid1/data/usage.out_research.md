# Research: sources/base-system/shadow/tests/usertools/useradd/10_useradd_usage-d_invalid1/data/usage.out

Source group: `group-007736-ed162de82468`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/10_useradd_usage-d_invalid1/data/usage.out`

- **Purpose**
  - Golden output fixture for a `useradd` test case where `-d` (home directory) is invalid.
  - Captures the exact stderr diagnostic expected from `useradd`.

- **Important symbols / configuration**
  - Message text: `useradd: invalid home directory '/home/no:body'`
  - Invalid value includes `:` in path (`/home/no:body`), which this test treats as rejected input.
  - File content is a single-line expected output (plus trailing newline).

- **Dependencies**
  - Consumed by the Shadow test harness comparing command output to `data/usage.out`.
  - Depends on `useradd` emitting this exact wording/format (program prefix, quoting, punctuation).

- **Integration role**
  - Acts as a regression check for argument validation and user-facing diagnostics in `useradd`.
  - Helps ensure invalid `-d` handling is stable across changes to option parsing/validation.

- **Risks**
  - **Brittleness:** exact-string matching can fail on harmless wording changes.
  - **Locale sensitivity:** if tests run under non-C locale, translated messages may break this fixture.
  - **Platform/version drift:** different builds may alter stderr formatting.

- **Study notes**
  - Treat this as a contract for CLI UX in tests, not just functional behavior.
  - When changing `useradd` diagnostics, update related fixtures and verify locale assumptions in the test environment.

