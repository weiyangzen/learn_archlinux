# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/13_chpasswd_usage-c_invalid/chpasswd.test

Source group: `group-007598-070572306844`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/13_chpasswd_usage-c_invalid/chpasswd.test`

### Purpose
Negative CLI test for `chpasswd`: verifies invalid crypt method handling (`--crypt-method SHA513`) in PAM test mode. It expects rejection, a specific exit code, and unchanged account databases.

### Important symbols / configuration
- `set -e`: fail-fast, with controlled exception around the expected failing command.
- Test harness hooks:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Safety/cleanup:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` until success path clears trap.
- Core assertion sequence:
  - `echo 'nobody:test' | chpasswd --crypt-method SHA513 2>tmp/usage.out`
  - Must fail, capture `status`, assert `status == 2`.
  - `diff -au data/usage.out tmp/usage.out` validates exact usage/error text.
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.

### Dependencies
- Runtime tools: `chpasswd`, `diff`, shell builtins.
- Project scripts/data:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
  - `data/usage.out`
  - writable `tmp/`.

### Integration role
Part of shadow’s usertools/PAM regression suite. Confirms argument validation behavior and non-destructive failure semantics for invalid crypt method input.

### Risks
- Brittle output match: exact `diff` against `data/usage.out` may break on wording/localization changes.
- Assumes exit code `2` is stable contract for usage errors.
- Requires controlled test environment with writable temp dir and mocked/restorable account files.

### Study notes
- The test title/log says “`-c` argument” while command uses long option `--crypt-method`; likely same feature path.
- Good example of negative test pattern: assert failure code + stderr + no side effects.

---

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/13_chpasswd_usage-c_invalid/config.txt`

### Purpose
Fixture metadata describing expected account/group topology used by this test case’s baseline config.

### Important symbols / configuration
- Commented password hints:
  - root: `rootF00barbaz`
  - myuser: `myuserF00barbaz`
  - note: “no testsuite password”
- Group membership/admin edge cases for user `foo`, including entries present only in one of `/etc/group` vs `/etc/gshadow`.

### Dependencies
- Consumed indirectly by the test harness/config generation in `common` scripts (not shown in provided chunk).
- Relates to baseline files under `config/etc/*` verified by `compare_file.pl`.

### Integration role
Defines structured fixture conditions so account DB snapshots are realistic and include asymmetric group/gshadow cases; supports integrity checks after failed `chpasswd`.

### Risks
- Human-readable format may depend on parser conventions not visible here.
- Drift risk if `config.txt` semantics and generated `config/etc/*` snapshots diverge.

### Study notes
- Presence/absence asymmetry (“only in /etc/group” / “only in /etc/gshadow”) suggests tests intentionally cover reconciliation edge cases, even when this specific case only checks “no mutation on failure.”

