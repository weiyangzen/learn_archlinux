# Research: sources/base-system/shadow/tests/usertools/useradd/26_useradd_usage-o_without-u/data/usage.out

Source group: `group-007800-b600f346878b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/26_useradd_usage-o_without-u/data/usage.out`

**Purpose**
- Golden output fixture for a `useradd` CLI test case where `-o` is used without `-u`.
- Captures both the specific validation error (`-o` requires `-u`) and the full usage/help text expected from the binary.

**Important symbols / configuration**
- Key diagnostic line: `useradd: -o flag is only allowed with the -u flag`.
- Usage forms encoded in output:
  - `useradd [options] LOGIN`
  - `useradd -D`
  - `useradd -D [options]`
- Option list is part of expected output contract (e.g., `-o/--non-unique`, `-u/--uid`, `-K`, `-R`, `-Z`, etc.).

**Dependencies**
- Depends on exact `useradd` help/usage formatting emitted by the built shadow `useradd` tool.
- Indirectly tied to build-time feature set (notably SELinux-related `-Z` option presence) and localization behavior (assumes English output).

**Integration role**
- Used by the test harness for output comparison in `26_useradd_usage-o_without-u`.
- Validates argument-parsing behavior and user-facing error semantics for an invalid option combination.

**Risks**
- Fragile against upstream wording/format changes in help text (line wraps, spacing, punctuation, option descriptions).
- Locale/environment drift can break expectations if output language differs.
- Feature-conditional options (e.g., SELinux) may cause mismatch across build configurations.

**Study notes**
- Treat this as a snapshot-style assertion file, not executable logic.
- When debugging failures, first check whether the break is semantic (error condition changed) vs cosmetic (usage formatting changed).
- If tests are intended to be portable across configs, consider whether strict full-text matching is too rigid for this fixture.

