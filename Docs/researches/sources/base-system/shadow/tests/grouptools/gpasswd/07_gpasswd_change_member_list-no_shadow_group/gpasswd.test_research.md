# Research: sources/base-system/shadow/tests/grouptools/gpasswd/07_gpasswd_change_member_list-no_shadow_group/gpasswd.test

Source group: `group-005770-189cfb571638`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/07_gpasswd_change_member_list-no_shadow_group/config.txt`

### Purpose
Defines the initial account/group fixture for this test scenario: `gpasswd` member-list change where the target group starts with one member and ends with none, in a setup described as “no shadow group”.

### Important Symbols / Configuration
- Commented credentials indicate expected test identities:
  - `root` password: `rootF00barbaz`
  - `myuser` password: `myuserF00barbaz`
- Effective fixture statement:
  - `user foo, in group users`
- “no testsuite password” implies the suite itself is not protected by an additional harness password gate here.

### Dependencies
- Consumed indirectly by shared test harness setup (`change_config` from common scripts) to materialize `/etc/*` state before running assertions.

### Integration Role
Acts as human-readable fixture metadata aligned with the `gpasswd.test` flow and expected `data/*` comparison outputs.

### Risks
- If fixture interpretation in `change_config` diverges from this text, test intent can drift silently.
- Password comments may become stale and mislead debugging if upstream defaults change.

### Study Notes
- Verify how `config.txt` is parsed/used (if at all directly) in `../../../common/config.sh`; this file may be descriptive rather than machine-consumed.
- Confirm what “no_shadow_group” maps to in actual `/etc/group` vs `/etc/gshadow` initial state.

---

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/07_gpasswd_change_member_list-no_shadow_group/gpasswd.test`

### Purpose
End-to-end regression test ensuring `gpasswd -M "" users` can clear all members from group `users` (transition `1 -> 0`) while preserving unrelated account/shadow integrity.

### Important Symbols / Configuration
- `set -e`: fail-fast on any command error.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core action:
  - `gpasswd -M "" users`
- Assertions via `compare_file.pl`:
  - `config/etc/passwd` vs `/etc/passwd`
  - `data/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `data/gshadow` vs `/etc/gshadow`

### Dependencies
- Runtime tools: `sh`, `gpasswd`, Perl script `compare_file.pl`.
- Test harness and fixture files under `common/`, `config/`, and `data/`.
- Requires privileges/capabilities to modify system account database files in test environment (likely isolated/chroot/containerized).

### Integration Role
One case in Shadow’s grouptools test matrix validating group membership editing semantics when shadow-group conditions are atypical. It checks both functional result (`group`/`gshadow`) and non-regression of unrelated databases (`passwd`/`shadow`).

### Risks
- High environmental coupling: accidental execution on a real host could alter live `/etc/*`.
- Ordering/cleanup risk if trap logic fails or is bypassed.
- Assertions are exact-file comparisons; minor format/order differences may cause brittle failures.

### Study Notes
- Inspect `data/group` and `data/gshadow` expected outputs to confirm exact semantics for empty member lists.
- Review `change_config` isolation guarantees before trusting this test in non-sandboxed runs.
- The test title says “no_shadow_group”; correlate with fixture and expected gshadow behavior to understand legacy/compat mode handling.

