# Research: sources/base-system/shadow/tests/grouptools/gpasswd/10_gpasswd_change_member_list-no_shadow_group/gpasswd.test

Source group: `group-005782-839ceb43be46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/10_gpasswd_change_member_list-no_shadow_group/config.txt`

### Purpose
Defines the test fixture assumptions for a `gpasswd` member-list update case where a non-shadow-group setup is being exercised.

### Important Symbols / Configuration
- Commented credential notes:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- Scenario statement: `user foo, in group users`

This indicates expected pre-test identity/group state, not executable logic.

### Dependencies
- Consumed indirectly by the surrounding test harness and fixture-loading helpers (from adjacent test infrastructure), not by shell execution directly.

### Integration Role
- Acts as declarative setup metadata for the directory’s test case.
- Helps align expected `/etc/*` fixture files and runtime identity assumptions before `gpasswd` is invoked.

### Risks
- If fixture state diverges from this text, maintainers may misread failures (doc/setup drift).
- Plaintext password hints are test-only but still sensitive in shared contexts.

### Study Notes
- Treat this as scenario documentation; authoritative behavior validation comes from expected data files and `gpasswd.test` assertions.


## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/10_gpasswd_change_member_list-no_shadow_group/gpasswd.test`

### Purpose
End-to-end regression test verifying `gpasswd -M foo users` correctly rewrites group membership while preserving unrelated account/shadow state.

### Important Symbols / Configuration
- `set -e`: fail fast on command errors.
- `log_start`, `log_status`: standardized test logging.
- `save_config` / `restore_config`: snapshot and rollback of system config files.
- `change_config`: applies test fixture configuration.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup + failure log on premature exit.
- Core action: `gpasswd -M foo users`.
- Verification via `../../../common/compare_file.pl` against:
  - `config/etc/passwd` vs `/etc/passwd`
  - `data/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `data/gshadow` vs `/etc/gshadow`

### Dependencies
- Shared harness scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Comparator utility:
  - `../../../common/compare_file.pl`
- System tool under test: `gpasswd`
- Expected fixture files under `config/` and `data/`.

### Integration Role
- One case in the `shadow` project’s grouptools test suite, focused on member-list replacement behavior in the “no_shadow_group” variant.
- Confirms both targeted mutation (`group`, `gshadow`) and non-regression of unrelated files (`passwd`, `shadow`).

### Risks
- Test operates on real `/etc/*` paths; correctness depends on reliable fixture swap/restore.
- Cleanup safety relies on trap path; abrupt external termination could still leave altered state.
- Relative-path coupling makes execution context sensitive (`cd $(dirname $0)` mitigates this).

### Study Notes
- Useful pattern for stateful system-file tests: snapshot, mutate once, file-level golden comparisons, guaranteed restore.
- The test title says “(1 -> 1 group)”, emphasizing replacement semantics, not additive member updates.

