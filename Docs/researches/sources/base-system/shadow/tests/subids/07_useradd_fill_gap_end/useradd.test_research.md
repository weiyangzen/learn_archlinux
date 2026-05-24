# Research: sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/useradd.test

Source group: `group-007002-dd80e72e1576`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/config.txt`

- Purpose: Placeholder manifest/config marker for this test case; currently empty.
- Important symbols/configuration: None defined in-file.
- Dependencies: Indirect only. The test behavior is driven by the sibling `config/` tree and `useradd.test`, not this file’s contents.
- Integration role: Likely used by higher-level test tooling as a per-case metadata slot; for this case, no overrides are declared.
- Risks: Empty file can be ambiguous for maintainers (intentional no-op vs missing data).
- Study notes: Treat as “no explicit case-level config in `config.txt`”; inspect `config/etc/*` fixtures for actual setup.

## FILE: `sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/useradd.test`

- Purpose: End-to-end regression test that verifies `useradd foo` appends subordinate UID/GID allocations at the end of `/etc/subuid` and `/etc/subgid` while also producing expected account DB updates.
- Important symbols/configuration:
- `set -e`: fail-fast execution.
- `log_start`, `log_status`: structured test status output.
- `save_config` / `change_config` / `restore_config`: snapshot, inject test fixtures, and restore host state.
- `trap '... restore_config' 0`: cleanup-on-exit safety net.
- Expected outputs come from `data/{passwd,group,shadow,gshadow,subuid,subgid}`.
- Dependencies:
- Sourced helpers: `../../common/config.sh`, `../../common/log.sh`.
- Verifiers: `../../common/compare_file.pl` (supports dynamic `@TODAY@` in `shadow` fixture) and `diff -au`.
- System tools/files: `useradd`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subuid`, `/etc/subgid`.
- Integration role:
- Part of `shadow` subid test matrix. This case seeds `/etc/subuid` and `/etc/subgid` with only `root:100000:599990001`, then expects `foo:600090001:10000`, validating “fill gap at end” allocation behavior.
- Also validates default account field population via `config/etc/default/useradd` (shell/home/inactive/expire reflected in expected `passwd`/`shadow`).
- Risks:
- Requires privileged/system-mutating execution; if cleanup is interrupted externally, host account files can be left modified.
- Strongly fixture-coupled; distro/tooling differences in `useradd` defaults can cause brittle failures.
- Relies on numeric boundary behavior in subid allocator; upstream algorithm changes will break expectations.
- Study notes:
- Fast path to understand intent: compare `config/etc/subuid` vs `data/subuid` and same for `subgid`.
- `compare_file.pl` normalizes date-sensitive fields, so `shadow` checks are deterministic despite day changes.
- Test’s core assertion is placement/allocation math in subid files; passwd/group checks are secondary integrity guards.

