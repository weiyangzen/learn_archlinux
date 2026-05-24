# Research: sources/base-system/shadow/tests/passwd/11_passwd_--mindays_root/passwd.test

Source group: `group-006865-1943de2a6ccd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/passwd/11_passwd_--mindays_root/passwd.test`

**Purpose**
- End-to-end regression test verifying that `root` can run `passwd --mindays 10 foo` and that account databases are updated exactly as expected.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- `log_start`, `log_status`: test lifecycle logging from shared helpers.
- `save_config` / `change_config` / `restore_config`: snapshot, stage, and revert test account files.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: default exit trap ensures cleanup and failure mark unless explicitly cleared.
- Golden files:
  - Output baseline: `data/passwd.out`
  - Shadow baseline: `data/shadow`
  - Unchanged baselines: `config/etc/passwd`, `config/etc/group`, `config/etc/gshadow`

**Dependencies**
- Shared scripts: `../../common/config.sh`, `../../common/log.sh`
- Tools: `passwd`, `diff`, `cat`, shell builtins
- Project helper: `../../common/compare_file.pl`
- Writable temp path: `tmp/passwd.out`
- Requires privilege/context where `passwd --mindays ...` and `/etc/*` checks are meaningful.

**Integration role**
- Part of the `shadow` passwd test matrix; specifically validates privileged `--mindays` behavior and protects against regressions in command output and `/etc/shadow` mutation semantics while confirming other account files remain unchanged.

**Risks / fragility**
- Output comparison is strict (`diff` vs `data/passwd.out`), so locale/message wording changes can break test.
- Assumes deterministic passwd output and file formatting.
- Hard-coded user `foo` must exist in staged config.
- If trap logic is disrupted, test environment contamination is possible (mitigated by explicit restore + trap clear on success).

**Study notes**
- This test is a good reference for the project’s test pattern:
  1. stage fixture files,
  2. run command,
  3. compare stdout,
  4. compare each account DB file,
  5. restore state.
- Behavioral expectation: only shadow aging fields change for target user; passwd/group/gshadow content should stay baseline-identical.

