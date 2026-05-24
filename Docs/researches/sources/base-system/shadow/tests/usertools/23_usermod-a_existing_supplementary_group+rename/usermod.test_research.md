# Research: sources/base-system/shadow/tests/usertools/23_usermod-a_existing_supplementary_group+rename/usermod.test

Source group: `group-007398-9d509fc4d486`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/23_usermod-a_existing_supplementary_group+rename/config.txt`

**Purpose**
- Defines the initial account/group state for a regression test around `usermod` behavior when combining rename (`-l`) with append supplementary groups (`-a -G`), including cases where membership/admin entries exist in only one backend file.

**Important symbols / configuration**
- Credentials are documented in comments for test harness use (`root`, `myuser`), with “no testsuite password” note.
- User under test: `foo`.
- Group-state matrix for `foo`:
  - `users`: membership only in `/etc/group`
  - `tty`: membership only in `/etc/gshadow`
  - `floppy`: existing membership
  - `disk`: admin-only
  - `fax`: admin + member
  - `cdrom`: admin + member only in `/etc/gshadow`
- This deliberately creates asymmetric `/etc/group` vs `/etc/gshadow` data to stress synchronization logic.

**Dependencies**
- Consumed by the surrounding shadow test harness (`change_config`/fixture setup in common scripts).
- Relies on shadow-utils understanding both group and gshadow semantics (member vs admin lists).

**Integration role**
- Serves as fixture input for the paired `usermod.test`; expected outputs in `data/*` are derived from this starting state.

**Risks**
- If fixture loading into system files is inconsistent, test may produce false failures.
- Asymmetric group/gshadow entries can expose distro/environment differences in normalization behavior.

**Study notes**
- Useful for studying edge cases where identity changes must preserve/transform memberships and admin roles across both `/etc/group` and `/etc/gshadow`.
- Highlights that “already member” handling should be idempotent when `-a -G` includes existing groups.

---

### `sources/base-system/shadow/tests/usertools/23_usermod-a_existing_supplementary_group+rename/usermod.test`

**Purpose**
- Executes and validates a specific regression scenario: rename user `foo` to `foo2` while appending supplementary groups including one already present (`floppy`).

**Important symbols / flow**
- `set -e`: fail-fast on command errors.
- Harness imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle:
  1. `save_config`
  2. `trap ... restore_config` on exit/failure
  3. `change_config` to apply fixture
  4. Run: `usermod -l foo2 -a -G bin,daemon,floppy foo`
  5. Verify `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `data/*` via `compare_file.pl`
  6. Log success and restore config

**Dependencies**
- Runtime dependency on `usermod` binary from shadow-utils.
- Test-framework dependencies: `config.sh`, `log.sh`, `compare_file.pl`, and expected files under `data/`.
- Requires privilege/context allowing writes to `/etc/*` within the test environment.

**Integration role**
- Part of shadow’s usertools test suite, validating cross-file consistency after combined rename + supplementary-group update.
- Guards against regressions in membership deduplication and rename propagation into account/group databases.

**Risks**
- Environment-coupled: direct comparison against `/etc/*` can be brittle outside controlled test containers/chroots.
- Trap is disabled only at end (`trap '' 0`), so premature exits rely entirely on cleanup path correctness.
- Behavior may vary if local NSS/PAM configuration interferes with plain-file assumptions.

**Study notes**
- Good reference for expected atomic behavior when multiple user attributes change in one `usermod` invocation.
- The presence of `floppy` in both prior state and `-G` list is the key idempotency check; expected data files are the authoritative truth for exact post-state.

