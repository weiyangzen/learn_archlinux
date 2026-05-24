# Research: sources/base-system/shadow/tests/usertools/useradd/49_useradd-G_invalid_group/useradd.test

Source group: `group-007889-6a36badcd407`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/49_useradd-G_invalid_group/config.txt`

### Purpose
Defines the fixture state for the `useradd` invalid-group test case: seeded users/groups and intentional `/etc/group` vs `/etc/gshadow` inconsistencies.

### Important symbols / configuration
- Commented credentials indicate known test passwords for root/myuser in this suite context.
- `user foo` membership/admin matrix is predeclared across groups:
  - Membership only in `/etc/group`: `users`
  - Membership only in `/etc/gshadow`: `tty`
  - Regular membership: `floppy`
  - Group admin only: `disk`
  - Admin + member: `fax`
  - Admin + member only in `/etc/gshadow`: `cdrom`
- These lines appear to drive config generation under `config/etc/*` used by file-compare checks.

### Dependencies
- Consumed indirectly by suite setup (`change_config`) to populate `/etc/{passwd,group,shadow,gshadow}` test state.

### Integration role
Provides a non-trivial baseline so `useradd -G ...` validation can be tested without mutating account databases on failure.

### Risks
- Ambiguous natural-language fixture format could be parser-sensitive.
- Intentional group/gshadow asymmetry may hide unrelated regressions if reused outside this test’s narrow intent.

### Study notes
- Key idea: fixture includes edge-case group admin/member placement to ensure failed `useradd` does not “repair” or alter any account file.
- Useful to compare with neighboring tests for expected exit code taxonomy (`6` here).

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/49_useradd-G_invalid_group/useradd.test`

### Purpose
Verifies `useradd` rejects invalid supplemental group list input and exits with the expected status while leaving all account DB files unchanged.

### Important symbols / configuration
- `set -e`: fail-fast script behavior.
- Sourced helpers:
  - `../../../common/config.sh` (`save_config`, `change_config`, `restore_config`)
  - `../../../common/log.sh` (`log_start`, `log_status`)
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup/log on any early exit.
- Core test command:
  - `useradd -G bin,adm,12,cdromm,adm foo`
  - Invalid tokens include numeric group `12` and misspelled `cdromm`; duplicate `adm` also present.
- Expected return code:
  - `status == 6`
- Output assertion:
  - `diff -au data/usage.out tmp/usage.out`
- State immutability checks:
  - `compare_file.pl` against all four files: passwd, group, shadow, gshadow.

### Dependencies
- Local fixture files under `config/etc/*`.
- Golden stderr file `data/usage.out`.
- Perl comparator `../../../common/compare_file.pl`.
- Runtime requires privileges/environment permitting `useradd` invocation in test harness.

### Integration role
Part of Shadow’s usertools regression suite; enforces CLI validation contract (`-G` parsing + exit code) and no-side-effect guarantees on invalid input.

### Risks
- Strict stderr diff can be brittle across localization/message wording changes.
- Exit code expectation (`6`) is implementation-specific; downstream patches may legitimately alter mapping.
- Test assumes deterministic `useradd` diagnostics ordering for mixed invalid/duplicate groups.

### Study notes
- This is both behavioral and integrity testing: command failure semantics plus full file non-modification.
- Trap handling is central; if modified, cleanup reliability and false positives become likely.

