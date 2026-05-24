# Research: sources/base-system/shadow/tests/usertools/useradd/30_useradd_usage-m_with-M/data/usage.out

Source group: `group-007816-99daf908ce2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/30_useradd_usage-m_with-M/data/usage.out`

**Purpose**
- Golden-output fixture for a `useradd` test case validating conflicting flags `-m` and `-M`.
- Captures both the exact conflict error line (`options -m and -M conflict`) and the full usage/help text expected from the binary.

**Important Symbols / Configuration**
- Conflict under test: `-m` (`--create-home`) vs `-M` (`--no-create-home`).
- Includes the command synopsis variants:
  - `useradd [options] LOGIN`
  - `useradd -D`
  - `useradd -D [options]`
- Enumerates supported options and descriptions; this effectively snapshots CLI surface/wording for the tested build.

**Dependencies**
- Depends on `useradd` help/diagnostic output format from the Shadow source/build under test.
- Coupled to locale/language assumptions (English output), terminal formatting, and option ordering in help text.
- Likely consumed by a test harness that compares stdout/stderr against this file byte-for-byte or line-for-line.

**Integration Role**
- Serves as expected output data in `30_useradd_usage-m_with-M` test flow.
- Ensures regression coverage for:
  - semantic conflict detection (`-m` with `-M`)
  - stable user-facing diagnostics and usage block.

**Risks**
- High brittleness: minor upstream wording, spacing, wrapping, or option-list changes can fail tests without functional regression.
- Localization/environment differences can break matching if tests are not forcing `C`/`POSIX` locale.
- If new options are added to `useradd`, this fixture may go stale and require synchronized updates.

**Study Notes**
- Treat this as a contract file for CLI UX, not business logic.
- When triaging failures, first distinguish:
  1. real behavior regressions (conflict not detected),
  2. textual drift (help text changed).
- Useful anchor for understanding current `useradd` option set and default diagnostics behavior in Shadow tests.

