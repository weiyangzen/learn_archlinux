# Research: sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/useradd.test

Source group: `group-007937-d306128ff125`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/config.txt`

### Purpose
Fixture description for the `useradd -K` test case. It documents the intended initial account/group state and edge conditions before running the test.

### Important Symbols / Configuration
- Password comments:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- Group membership/admin matrix for user `foo`, including split-state cases:
  - Present only in `/etc/group` (`users`)
  - Present only in `/etc/gshadow` (`tty`, `cdrom`)
  - Normal membership (`floppy`)
  - Group admin only (`disk`)
  - Both admin and member (`fax`, `cdrom`)

### Dependencies
- Consumed indirectly by shared test harness scripts (`common/config.sh` / environment setup), not by shell logic in this file itself.
- Relies on shadow-utils test infrastructure understanding this text format.

### Integration Role
Defines baseline semantics for account/group files that the test directory expects when validating `useradd` behavior under overridden defaults (`-K PASS_MAX_DAYS=42`).

### Risks
- Human-readable fixture can drift from actual generated baseline files in `data/`, causing confusing failures.
- Split membership/admin definitions across `/etc/group` vs `/etc/gshadow` are subtle; easy to misread during debugging.

### Study Notes
- Treat this as scenario documentation, not executable config syntax.
- Focus on why cross-file group state exists: it stresses reconciliation behavior when user/group metadata is inconsistent across databases.

---

## `sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/useradd.test`

### Purpose
Executable regression test verifying `useradd` accepts `-K PASS_MAX_DAYS=42` and produces exact expected account database outputs.

### Important Symbols / Configuration
- `set -e`: hard fail on command errors.
- `save_config` / `restore_config`: snapshot and rollback of system account files.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: cleanup + failure logging on exit unless cleared.
- Core action:
  - `useradd -K PASS_MAX_DAYS=42 foo`
- Verification:
  - `compare_file.pl` checks `data/{passwd,group,shadow,gshadow}` against `/etc/*`.

### Dependencies
- Shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- External command under test: `useradd` (shadow-utils).
- Requires writable test environment with controlled `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

### Integration Role
Part of shadow-utils usertools test suite; validates policy-override path (`-K`) and guards against regressions in user creation affecting all four account DB files.

### Risks
- Highly environment-sensitive: direct comparisons to `/etc/*` require isolated test sandbox/chroot.
- `trap ... 0` (EXIT trap) can mask nuanced failure origins if logs are sparse.
- Exact file comparison is brittle if upstream defaults/ordering change (even semantically equivalent output).

### Study Notes
- Read alongside `data/` expected files to understand what `PASS_MAX_DAYS=42` changes in `/etc/shadow`.
- Confirm whether `change_config` seeds the mixed group/gshadow state from `config.txt`; that link is implied but not shown here.
- If porting test harness, preserve cleanup ordering (`restore_config` and trap clearing) to avoid contaminating subsequent tests.

