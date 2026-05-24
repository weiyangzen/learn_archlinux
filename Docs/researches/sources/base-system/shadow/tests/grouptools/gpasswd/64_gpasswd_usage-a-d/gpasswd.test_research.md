# Research: sources/base-system/shadow/tests/grouptools/gpasswd/64_gpasswd_usage-a-d/gpasswd.test

Source group: `group-005987-544777d36710`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/64_gpasswd_usage-a-d/config.txt`

- **Purpose**: Human-readable fixture notes describing user/group state expected by this test case.
- **Important symbols/config**:  
  - Declares passwords for `root` and `myuser` (commented metadata).  
  - Describes `foo` memberships/admin roles across `users`, `tty`, `floppy`, `disk`, `fax`, `cdrom`.  
  - Explicitly calls out split state between `/etc/group` and `/etc/gshadow` for some groups.
- **Dependencies**: Consumed indirectly by test harness config material under `config/etc/*`; this file itself is descriptive, not executable.
- **Integration role**: Documents the baseline identity database scenario used when `change_config` applies fixture files before running `gpasswd`.
- **Risks**: Drift between this prose and actual `config/etc/{group,gshadow}` fixture content can mislead debugging.
- **Study notes**: The asymmetric entries (`only in /etc/group` vs `only in /etc/gshadow`) indicate tests are intentionally covering edge consistency conditions in group databases.

### `sources/base-system/shadow/tests/grouptools/gpasswd/64_gpasswd_usage-a-d/gpasswd.test`

- **Purpose**: Verifies `gpasswd` prints usage and exits with code `2` when mutually exclusive options are combined (`-a` with `-d`).
- **Important symbols/config**:  
  - `set -e` for fail-fast behavior.  
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.  
  - `save_config`, `change_config`, `restore_config` lifecycle.  
  - Exit trap marks failure unless cleared at success path.  
  - Core check: `gpasswd -a root -d root users` must fail; captured stderr goes to `tmp/usage.out`.  
  - Exact output asserted via `diff -au data/usage.out tmp/usage.out`.  
  - Postcondition checks: `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged via `compare_file.pl`.
- **Dependencies**: `gpasswd` binary, shell tools (`diff`, `cat`, `test`), shared harness scripts, fixture files under `config/etc/*`, expected output file `data/usage.out`, Perl comparator script.
- **Integration role**: Negative CLI-UX regression test in Shadow’s grouptools suite; ensures parser/option-validation behavior and no side effects on account databases.
- **Risks**:  
  - Exact stderr diff is brittle to wording/format/localization changes.  
  - Assumes stable exit code semantics (`2`) across builds.  
  - Requires controlled environment and writable temp paths.
- **Study notes**: This case validates both **error contract** (status + usage text) and **state safety** (no file mutation), which is stronger than checking return code alone.

