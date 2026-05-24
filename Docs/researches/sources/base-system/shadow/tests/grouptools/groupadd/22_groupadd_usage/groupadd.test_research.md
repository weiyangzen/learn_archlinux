# Research: sources/base-system/shadow/tests/grouptools/groupadd/22_groupadd_usage/groupadd.test

Source group: `group-006094-fbd7899069cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/22_groupadd_usage/config.txt`

**Purpose**
- Defines the synthetic account/group state used by this test scenario, including deliberate `/etc/group` vs `/etc/gshadow` asymmetries.

**Important symbols / configuration**
- Commented credentials document fixture expectations:
  - root password marker: `rootF00barbaz`
  - user password marker: `myuserF00barbaz`
- Group membership/admin matrix for `foo`:
  - `users`: only in `/etc/group`
  - `tty`: only in `/etc/gshadow`
  - `floppy`: normal membership
  - `disk`: admin only
  - `fax`: admin + member
  - `cdrom`: admin + member, only in `/etc/gshadow`

**Dependencies**
- Consumed indirectly by harness setup (`change_config`/fixture staging in shared test framework).

**Integration role**
- Provides a non-trivial baseline so `groupadd -h` can be validated without accidental file mutations across mixed-consistency group databases.

**Risks**
- Fixture relies on nuanced group/gshadow divergence; if harness normalization changes, intended edge conditions may be lost.
- Password comments can be mistaken as active config, but they are documentation hints only.

**Study notes**
- The asymmetries are intentional test pressure: usage/help path should be read-only regardless of backend file inconsistencies.


## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/22_groupadd_usage/groupadd.test`

**Purpose**
- Verifies that `groupadd -h` prints the expected usage text and does not modify account database files.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- Shared harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `save_config` → snapshot system files
  - `change_config` → apply test fixture
  - `restore_config` → cleanup
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core assertions:
  - `groupadd -h > tmp/usage.out`
  - `diff -au data/usage.out tmp/usage.out`
  - compare immutability of `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` via `compare_file.pl`.

**Dependencies**
- External binaries/scripts: `groupadd`, `diff`, `cat`, `rm`, `compare_file.pl`.
- Expected output golden file: `data/usage.out`.
- Fixture files under `config/etc/*`.

**Integration role**
- One case in shadow’s grouptools regression suite; protects CLI help behavior and read-only semantics of a non-mutating command path.

**Risks**
- Usage text check is brittle to upstream wording/format or localization changes.
- Requires privileged/environment-controlled test context because it touches real `/etc/*` during fixture swap.
- Trap on `0` (EXIT) depends on explicit `trap '' 0` at end to avoid false failure logging; fragile if flow is edited.

**Study notes**
- Test intentionally combines functional output validation with side-effect validation.
- Good reference pattern for “help/usage should not mutate state” tests in other account-management tools.

