# Research: sources/base-system/shadow/tests/subids/25_usermod_add_range/usermod.test

Source group: `group-007074-0c52599c903c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/25_usermod_add_range/config.txt`

**Purpose**
- Human-readable fixture description for the test scenario around `usermod` subid range addition.

**Important symbols / configuration**
- Defines user `foo` with intentionally mixed group state:
  - Membership only in `/etc/group` (`users`)
  - Membership only in `/etc/gshadow` (`tty`)
  - Normal membership (`floppy`)
  - Group admin-only (`disk`)
  - Admin+member (`fax`)
  - Admin+member only in `/etc/gshadow` (`cdrom`)
- This creates asymmetric `/etc/group` vs `/etc/gshadow` data to stress behavior under imperfect account DB consistency.

**Dependencies**
- Consumed by test harness/config scripts (exact parser not shown here).
- Relies on shadow test framework conventions for building `config/etc/*` files.

**Integration role**
- Provides preconditions for `25_usermod_add_range/usermod.test`, ensuring subid operations are tested while account/group metadata is non-trivial.

**Risks**
- If fixture-to-file generation changes, this text can drift from effective test state.
- Mixed group/gshadow state may hide failures if comparison focuses only on subid files (though this test also checks core account files unchanged).

**Study notes**
- The scenario is designed to prove `usermod -v/-w` affects subuid/subgid only, not group membership/admin relations.

---

### `sources/base-system/shadow/tests/subids/25_usermod_add_range/usermod.test`

**Purpose**
- End-to-end shell test verifying `usermod` can add one subuid and one subgid range for user `foo` and leave passwd/group/shadow/gshadow intact.

**Important symbols / flow**
- `set -e`: abort on first command failure.
- `save_config` / `change_config` / `restore_config`: test harness lifecycle hooks (from sourced common scripts).
- `trap 'log_status ... "FAILURE"; restore_config' 0`: fail-safe cleanup on exit.
- Core action:
  - `usermod -v 120000-120500 -w 150000-150501 foo`
- Verification via `../../common/compare_file.pl` against expected fixtures:
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
  - `/etc/subgid`, `/etc/subuid`
- On success: logs success, restores config, clears trap.

**Dependencies**
- Shell runtime (`/bin/sh`), `usermod` binary, Perl compare script.
- Common framework scripts:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Expected data files:
  - `config/etc/*`
  - `data/subgid`, `data/subuid`

**Integration role**
- Part of shadow’s subid test matrix; validates that range-add flags (`-v`, `-w`) update subordinate ID databases without collateral account DB mutation.

**Risks**
- Requires environment where editing `/etc/*` test copies is permitted by harness; brittle outside intended test container/chroot.
- Hardcoded ranges may conflict if harness isolation is broken.
- `cd $(dirname $0)` is unquoted (minor path-with-spaces fragility).

**Study notes**
- Range sizes are asymmetric (`120000-120500` = 501 IDs, `150000-150501` = 502 IDs), likely intentional to confirm exact endpoint handling.
- The test asserts both positive effect (subid files changed as expected) and non-regression (identity/group files unchanged).

