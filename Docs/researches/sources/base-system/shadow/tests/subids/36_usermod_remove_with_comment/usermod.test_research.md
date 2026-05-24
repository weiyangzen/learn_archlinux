# Research: sources/base-system/shadow/tests/subids/36_usermod_remove_with_comment/usermod.test

Source group: `group-007118-5420a8fabc46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/36_usermod_remove_with_comment/config.txt`

**Purpose**
- Test fixture description for user/group state around `foo`, especially mixed membership/admin entries and asymmetric presence between `/etc/group` and `/etc/gshadow`.

**Important Symbols / Configuration**
- Declares scenarios:
  - `foo` member in `users` only via `/etc/group`
  - `foo` member in `tty` only via `/etc/gshadow`
  - `foo` member in `floppy`
  - `foo` admin of `disk`
  - `foo` admin+member of `fax`
  - `foo` admin+member of `cdrom`, only in `/etc/gshadow`
- This is human-readable metadata, not executable config.

**Dependencies**
- Indirectly depends on matching fixture files under `config/etc/*` and `data/*` used by the test script.

**Integration Role**
- Documents edge-case group/gshadow divergence that the test must preserve while removing subid ranges.

**Risks**
- If fixture files drift from this description, test intent becomes unclear.
- Asymmetric group/gshadow entries are fragile and easy to “normalize” accidentally in refactors.

**Study Notes**
- Treat this as intent/spec text for fixture topology, especially for comment-preservation and non-subid account data stability.


### `sources/base-system/shadow/tests/subids/36_usermod_remove_with_comment/usermod.test`

**Purpose**
- End-to-end regression test ensuring `usermod -V/-W` removes target subuid/subgid ranges for `foo` while preserving other account files (and comments per test title/log message intent).

**Important Symbols / Configuration**
- `set -e`: fail fast on command errors.
- `save_config`, `change_config`, `restore_config`: test environment lifecycle from `../../common/config.sh`.
- `trap '...restore_config' 0`: cleanup + failure logging on exit unless cleared.
- Core operation:
  - `usermod -V 100000-109999 -W 100000-109999 foo`
- Verification:
  - `../../common/compare_file.pl` against expected fixtures for:
    - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
    - `/etc/subgid`, `/etc/subuid`

**Dependencies**
- Shell + `usermod` binary behavior from Shadow utilities.
- Shared harness scripts:
  - `../../common/config.sh`
  - `../../common/log.sh`
  - `../../common/compare_file.pl`
- Expected files in `config/etc/*` and `data/{subuid,subgid}`.

**Integration Role**
- Belongs to subids test suite; validates a specific removal path with full-system-file consistency checks, guarding against unintended edits outside subid files.

**Risks**
- Requires privileged/system-like test context (writes to `/etc/*` in harness-managed environment).
- Brittle if `usermod` output semantics or file formatting change (exact compare).
- Comment-preservation is implied by title/log and expected fixture content, not explicitly asserted beyond file equality.

**Study Notes**
- This is primarily a fixture-diff regression test, not unit logic.
- The strongest signal of expected behavior is in expected files, so reviewing `config/etc/*` and `data/*` is essential for deeper understanding.

