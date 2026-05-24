# Research: sources/base-system/shadow/tests/usertools/useradd/35_useradd_default_GROUP_name/useradd.test

Source group: `group-007833-4939911a3a3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/35_useradd_default_GROUP_name/config.txt`

### Purpose
Defines the pre-test account/group state assumptions for validating `useradd -N` behavior when `GROUP` default is used.

### Important symbols / configuration
- Human-readable fixture notes describe expected memberships/admin roles for user `foo`.
- Key scenario details:
  - `foo` is in `users` only via `/etc/group`.
  - `foo` is in `tty` only via `/etc/gshadow`.
  - `foo` is member/admin in several groups (`floppy`, `disk`, `fax`, `cdrom`) with mixed `/etc/group` vs `/etc/gshadow` presence.
- Includes credential comments (`root`, `myuser`) likely for broader test environment setup context.

### Dependencies
- Indirectly depends on test harness logic that applies `change_config` and uses `config/etc/group` + `config/etc/gshadow` as expected outputs.
- Relies on shadow-utils semantics for split group metadata across group/gshadow files.

### Integration role
Acts as scenario documentation for the test directory; helps explain why expected group/gshadow outputs include asymmetric entries.

### Risks
- This file is descriptive, not executable; drift can occur if comments no longer match actual fixture files.
- Ambiguity if maintainers treat comments as authoritative without validating against `config/etc/*`.

### Study notes
- Treat as intent/spec notes for fixture interpretation.
- Cross-check against actual expected files when debugging failures; comments alone are insufficient for exact assertions.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/35_useradd_default_GROUP_name/useradd.test`

### Purpose
Executable regression test ensuring `useradd -N foo` honors configured default `GROUP` behavior (no per-user group creation, expected membership updates).

### Important symbols / configuration
- `set -e`: aborts immediately on command failure.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Test lifecycle:
  - `save_config`
  - `trap '... restore_config' 0` for cleanup on exit/failure
  - `change_config`
  - run `useradd -N foo`
  - compare `/etc/{passwd,group,shadow,gshadow}` against expected fixtures via `compare_file.pl`
  - mark success, restore config, clear trap

### Dependencies
- Shell environment with `useradd` and permission to modify system account DB files (likely isolated test root/chroot).
- Shared harness functions from `common/config.sh` and logging from `common/log.sh`.
- Perl comparator `../../../common/compare_file.pl`.
- Expected files under `data/` and `config/etc/`.

### Integration role
One case in shadow’s usertools test matrix, specifically covering `GROUP` default handling when `-N` is used.

### Risks
- Heavy reliance on global system files (`/etc/*`) means isolation mistakes can cause host contamination or flaky failures.
- Exit trap is robust, but any harness bug in `restore_config` could leave modified state.
- Assertions are full-file comparisons; unrelated formatting/order differences could fail test even if semantics are correct.

### Study notes
- Fast way to inspect failures: check which compare step failed (`passwd`, `group`, `shadow`, `gshadow`) to localize logic path.
- Focus on differences between `/etc/group` and `/etc/gshadow` expectations; this test intentionally exercises asymmetric membership/admin data.

