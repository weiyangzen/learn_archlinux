# Research: sources/base-system/shadow/tests/chsh/12_chsh_warning_missing_shell/data/chsh.err

Source group: `group-004816-6a1e8c226dc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chsh/12_chsh_warning_missing_shell/data/chsh.err`

**Purpose**
- Golden stderr fixture for a `chsh` test case where the target login shell path is missing.
- Confirms `chsh` emits a warning (not necessarily a hard failure) when shell file does not exist.

**Important symbols / configuration**
- Exact expected message: `chsh: Warning: /tmp/bash does not exist`
- Path under test is `/tmp/bash`; wording/capitalization/punctuation are part of the assertion surface.

**Dependencies**
- Consumed by the test harness for output comparison (stderr matching).
- Coupled to `chsh` warning text format in Shadow’s implementation.

**Integration role**
- Verifies user-facing diagnostics for invalid shell paths in the `tests/chsh/12_chsh_warning_missing_shell` scenario.
- Works alongside the test `passwd` fixture to trigger the warning condition.

**Risks**
- Brittle against message text changes, localization, or formatting differences.
- Environment differences (if warning path changes) can invalidate fixture.

**Study notes**
- Treat as a snapshot contract of stderr behavior.
- If tests fail here, first check whether behavior changed or only message text changed.

---

## FILE: `sources/base-system/shadow/tests/chsh/12_chsh_warning_missing_shell/data/passwd`

**Purpose**
- Synthetic passwd database fixture used by the `chsh` test scenario.
- Encodes users and shells, including one intentionally missing shell path to drive warning behavior.

**Important symbols / configuration**
- passwd(5)-style records: `name:passwd:uid:gid:gecos:home:shell`.
- Key record: `bin:x:2:2:bin:/bin:/tmp/bash` (nonexistent shell path referenced by warning fixture).
- Test users present: `myuser` and `myuser2` with high UIDs (`424242`, `424243`) for non-system-user operations.
- Mix of valid shells (`/bin/sh`, `/bin/bash`) and restricted shell (`/bin/false`) to cover realistic baseline entries.

**Dependencies**
- Parsed by test tooling or Shadow utilities as a replacement/fixture passwd source.
- Semantically linked to `chsh.err` expected warning on `/tmp/bash`.

**Integration role**
- Provides deterministic account state for `12_chsh_warning_missing_shell`.
- Enables reproducible shell-validation behavior without touching host `/etc/passwd`.

**Risks**
- Assumes parser tolerance for this exact dataset and ordering.
- If test logic targets a different account than `bin`, warning expectation can desynchronize.
- Any fixture edit to shell paths can silently change scenario intent.

**Study notes**
- Focus on the shell field in each entry; it is the behavior driver for this test.
- `bin` entry is the critical trigger; other entries are mostly background realism and lookup stability.

