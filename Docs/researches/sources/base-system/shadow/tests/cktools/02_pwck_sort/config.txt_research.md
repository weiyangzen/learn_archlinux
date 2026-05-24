# Research: sources/base-system/shadow/tests/cktools/02_pwck_sort/config.txt

Source group: `group-004830-755e00748ee0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/02_pwck_sort/config.txt`

### Purpose
Defines the test fixture inputs for the `02_pwck_sort` case, describing account/password expectations and at least one user/group relation used when test data is applied.

### Important symbols / configuration
- Commented metadata:
  - `# no testsuite password`
  - `# root password: rootF00barbaz`
  - `# myuser password: myuserF00barbaz`
- Declarative line:
  - `user foo, in group users`
- This appears to be consumed by shared test helpers (not directly executed here).

### Dependencies
- Indirect dependency on the parsing logic in shared test scripts (likely in `../../common/config.sh` via `change_config`).
- Depends on baseline system account/group files being rewriteable in the test environment.

### Integration role
Acts as per-test input that shapes `/etc/{passwd,group,shadow,gshadow}` state before `pwck -s` runs in `pwck.test`.

### Risks
- Format sensitivity: if the parser expects strict grammar, small text changes can silently break setup.
- Ambiguity from commented password lines: if comments drift from actual fixture generation behavior, documentation and reality diverge.

### Study notes
- Confirm exact mini-language supported by `change_config` for `config.txt`.
- Verify whether commented password hints are purely documentation or interpreted by tooling.


## FILE: `sources/base-system/shadow/tests/cktools/02_pwck_sort/pwck.test`

### Purpose
End-to-end shell test validating that `pwck -s` sorts passwd-related entries and preserves expected synchronized state across passwd/group/shadow/gshadow files.

### Important symbols / configuration
- `set -e`: fail fast on command errors.
- `cd $(dirname $0)`: run relative to test directory.
- Shared includes:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
- Lifecycle calls:
  - `save_config`
  - `change_config`
  - `restore_config`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core command:
  - `pwck -s`
- Assertions via:
  - `../../common/compare_file.pl <expected> <actual>`
- Success path:
  - `log_status "$0" "SUCCESS"`
  - `restore_config`
  - `trap '' 0` (disables EXIT trap after cleanup)

### Dependencies
- Runtime tools: `/bin/sh`, `pwck`, Perl (for `compare_file.pl`).
- Shared harness files in `../../common/`.
- Expected fixture files:
  - `data/passwd`
  - `data/shadow`
  - `config/etc/group`
  - `config/etc/gshadow`
- Requires permission to read/write system account DB files in test context.

### Integration role
This is a harness-driven regression test in `shadow` cktools suite, checking sort behavior and cross-file consistency after mutation.

### Risks
- High-environment coupling: writes/checks against `/etc/*`; unsafe outside isolated test env.
- `set -e` + trap can mask the exact failing command unless logs are detailed.
- `pwck` behavior may vary with distro patches, causing expected-file drift.

### Study notes
- Trace `save_config/change_config/restore_config` to understand isolation strategy.
- Inspect expected files under `data/` and `config/etc/` to see exact sort order assumptions.
- Check whether `compare_file.pl` is strict byte-compare or normalization-aware.

