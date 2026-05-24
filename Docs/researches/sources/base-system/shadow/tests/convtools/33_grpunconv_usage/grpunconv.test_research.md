# Research: sources/base-system/shadow/tests/convtools/33_grpunconv_usage/grpunconv.test

Source group: `group-005123-69c700376b2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/convtools/33_grpunconv_usage/config.txt`

- **Purpose**
  - Documents the synthetic account/group state used by this test case for `grpunconv` usage behavior.
  - Encodes intentional split/overlap cases between `/etc/group` and `/etc/gshadow`.

- **Important symbols / configuration**
  - Comments note test passwords (not directly consumed in this snippet, but indicate fixture identity):
    - `root` / `myuser` passwords.
  - User/group topology for `foo`:
    - Member in `users` only via `/etc/group`.
    - Member in `tty` only via `/etc/gshadow`.
    - Member in `floppy`.
    - Admin of `disk`.
    - Admin+member of `fax`.
    - Admin+member of `cdrom` only via `/etc/gshadow`.
  - These lines define expected fixture semantics for conversion tools.

- **Dependencies**
  - Used indirectly by test harness fixture setup (`change_config`/`save_config` flow in test script).
  - Depends on surrounding `config/etc/*` files matching these declarations.

- **Integration role**
  - Provides scenario metadata for a convtools test case focused on `grpunconv` invocation that should not mutate account DB files.

- **Risks**
  - Drift risk: comments and actual `config/etc/group`/`gshadow` can diverge.
  - Ambiguity risk: “only in …” constraints are critical; if fixture generation ignores them, regression signals weaken.

- **Study notes**
  - This fixture is useful for validating that even with non-trivial group/admin mappings, `grpunconv -h` remains side-effect free.


### FILE: `sources/base-system/shadow/tests/convtools/33_grpunconv_usage/grpunconv.test`

- **Purpose**
  - Verifies `grpunconv` can print usage/help text and does not modify passwd/group/shadow/gshadow state.

- **Important symbols / configuration**
  - `set -e`: fail fast on command errors.
  - `cd $(dirname $0)`: run relative to test directory.
  - Sources shared harness:
    - `../../common/config.sh`
    - `../../common/log.sh`
  - Lifecycle controls:
    - `save_config`, `change_config`, `restore_config`
    - `trap '...FAILURE...restore_config' 0` for cleanup on exit/error.
  - Core assertions:
    - `grpunconv -h > tmp/usage.out`
    - `diff -au data/usage.out tmp/usage.out` for exact usage output check.
    - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixture copies.

- **Dependencies**
  - Runtime binaries/scripts: `grpunconv`, `diff`, `cat`, Perl (`compare_file.pl`).
  - Test data paths: `data/usage.out`, `config/etc/*`, writable `tmp/`.
  - Shared framework behavior from `config.sh`/`log.sh`.

- **Integration role**
  - Part of `shadow` convtools regression suite; guards CLI contract (`-h`) and no-op safety on system account files.

- **Risks**
  - Environment coupling: relies on ability to stage/compare real `/etc/*` via harness.
  - Output brittleness: strict diff may fail on harmless upstream wording/format changes.
  - Minor inconsistency: comment says `grpunconv -Z`, command uses `-h` (comment drift).

- **Study notes**
  - Strong negative-test pattern: run read-only-style command, then assert zero filesystem/account DB mutation.
  - Trap/reset pattern is central to keeping host test state recoverable.

