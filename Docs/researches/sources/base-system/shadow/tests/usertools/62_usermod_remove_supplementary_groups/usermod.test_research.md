# Research: sources/base-system/shadow/tests/usertools/62_usermod_remove_supplementary_groups/usermod.test

Source group: `group-007554-12e18f73326d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/62_usermod_remove_supplementary_groups/config.txt`

### Purpose
Defines the initial test fixture state for users/groups used by the `usermod -rG` scenario: two users (`foo`, `bar`) with baseline membership in `users`, plus supplementary memberships (`foo` in `floppy`, `bar` in `fax`).

### Important symbols / configuration
- `foo` and `bar`: target accounts for membership mutation and non-mutation checks.
- Group membership constraints:
  - `users` appears to be listed only in `/etc/group` for both users.
  - `foo` supplementary: `floppy`
  - `bar` supplementary: `fax`
- This text is declarative fixture guidance; actual authoritative expected files are referenced in test script (`data/group`, `data/gshadow`, etc.).

### Dependencies
- Consumed indirectly by the test harness’s config switching (`change_config`) and expected-file comparisons.
- Depends on surrounding fixture directories (`config/`, `data/`) not shown here.

### Integration role
Acts as human-readable scenario contract for test setup: removal request targets `foo`, and membership for `bar` should remain unaffected.

### Risks
- Ambiguity risk: comments like “only in /etc/group” can drift from true fixture state if expected files change.
- If fixture and expected outputs diverge, this file may mislead debugging because it is not machine-validated itself.

### Study notes
- Compare this fixture text against `data/group`/`data/gshadow` when investigating failures to confirm it still matches expected post-conditions.


## FILE: `sources/base-system/shadow/tests/usertools/62_usermod_remove_supplementary_groups/usermod.test`

### Purpose
End-to-end regression test ensuring `usermod` can remove supplementary group memberships via `-rG` without damaging unrelated account databases.

### Important symbols / configuration
- `set -e`: fail-fast behavior.
- Harness imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core operations:
  - `usermod -rG "floppy" foo`
  - `usermod -rG "fax" foo`
- Validation checks:
  - `compare_file.pl` on `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
  - Uses expected files from `config/etc/*` and `data/*`.

### Dependencies
- System tool under test: `usermod`.
- Perl comparator: `../../common/compare_file.pl`.
- Test harness shell libraries for logging and fixture switching.
- Writable test environment where `/etc/*` can be safely replaced/restored by harness.

### Integration role
Part of Shadow’s usertools test suite; verifies group-removal semantics plus database consistency after modifications. It checks both direct target effect (group files) and no unintended changes (passwd/shadow).

### Risks
- Potential semantic edge: second call removes `foo` from `fax`, where fixture says `foo` is not in `fax`; behavior may rely on `usermod` treating this as non-fatal/no-op.
- Strong reliance on harness cleanup; interrupted runs could leave modified `/etc/*` if trap/restore fails.
- Test asserts exact file equality, so harmless formatting/order differences could fail test depending on comparator strictness.

### Study notes
- Confirm expected `data/group` and `data/gshadow` explicitly encode unchanged `bar` membership.
- Review `change_config` implementation to understand isolation guarantees and whether this runs in chroot/container vs host-like environment.


