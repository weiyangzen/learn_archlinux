# Research: sources/base-system/shadow/tests/grouptools/groupadd/05_groupadd_set_GID/groupadd.test

Source group: `group-006027-dbf35f3c0558`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/05_groupadd_set_GID/config.txt`

### Purpose
Defines the test fixture assumptions for this case: credentials used by the broader testsuite and the precondition that user `foo` exists and is in group `users`.

### Important symbols / configuration
- Commented credentials:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- State note: `user foo, in group users`

### Dependencies
- Consumed indirectly by the test harness/config tooling (`config.sh` and fixture setup flow), not executed itself.

### Integration role
- Serves as human-readable and fixture metadata for the `groupadd` GID-setting test scenario.
- Helps align expected `/etc/*` baseline files under `config/` and `data/`.

### Risks
- Credentials in plain text (even test-only) can be copied into unsafe contexts.
- If fixture state drifts (e.g., `foo` not present/in `users`), downstream assertions may fail in non-obvious ways.

### Study notes
- This file is mostly declarative context; behavior is enforced in `groupadd.test` plus expected output files.

---

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/05_groupadd_set_GID/groupadd.test`

### Purpose
End-to-end shell test verifying `groupadd` can create group `foo` with explicit GID `1500`, and that account databases match expected outputs.

### Important symbols / configuration
- `set -e`: fail fast on command errors.
- Harness imports:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- Lifecycle calls:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core action:
  - `groupadd -g 1500 foo`
- Verification checks (exact file comparison):
  - `config/etc/passwd` vs `/etc/passwd`
  - `data/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `data/gshadow` vs `/etc/gshadow`

### Dependencies
- External command: `groupadd` (from shadow tools).
- Common test utilities/scripts:
  - `config.sh`, `log.sh`, `compare_file.pl`
- Expected fixture files in `config/` and `data/`.

### Integration role
- One targeted case within shadow’s grouptools/groupadd suite for explicit GID assignment behavior.
- Validates not only `/etc/group` change but also that unrelated auth files remain consistent with expectations.

### Risks
- Description string has a likely typo: says `groupadd -p 1500 foo` while command uses `-g`; could confuse debugging.
- Uses real `/etc/*` paths, so isolation correctness depends entirely on `change_config`/`restore_config`.
- Full-file comparisons can be brittle if environment injects unrelated entries.

### Study notes
- Good pattern for deterministic system-tool testing: snapshot, mutate, compare canonical files, restore.
- Review `common/config.sh` to understand namespace isolation and how `/etc/*` redirection is achieved.

