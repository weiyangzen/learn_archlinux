# Research: sources/base-system/shadow/tests/subids/23_usermod_create_subids_ranges/usermod.test

Source group: `group-007066-fd52ffd1fb01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/23_usermod_create_subids_ranges/config.txt`

**Purpose**
- Declares the initial account/group topology for test user `foo`, including intentionally asymmetric entries across `/etc/group` and `/etc/gshadow`, to validate `usermod` behavior under non-ideal but realistic NSS file states.

**Important Symbols / Configuration**
- `foo` appears in multiple roles:
  - Member in `users` only via `/etc/group`.
  - Member in `tty` only via `/etc/gshadow`.
  - Member in `floppy`.
  - Admin of `disk`.
  - Admin+member of `fax`.
  - Admin+member of `cdrom` only via `/etc/gshadow`.
- These lines encode edge cases where group/gshadow membership/admin records are not fully mirrored.

**Dependencies**
- Consumed indirectly by test harness setup (`change_config`/fixture provisioning from shared test infra).
- Relies on shadow test framework conventions for generating `config/etc/{group,gshadow,...}` expected state.

**Integration Role**
- Serves as a precondition fixture for `usermod.test`; ensures subid updates are tested without regressing unrelated group/admin mappings.

**Risks**
- Divergent `/etc/group` vs `/etc/gshadow` state can hide failures if assertions focus only on subid files.
- If fixture application logic changes, these asymmetric cases may stop being represented and reduce coverage.

**Study Notes**
- This fixture is mainly about preserving identity/group integrity while subuid/subgid ranges are modified.
- Useful for understanding shadow’s tolerance of partial group metadata synchronization.

---

## FILE: `sources/base-system/shadow/tests/subids/23_usermod_create_subids_ranges/usermod.test`

**Purpose**
- End-to-end shell test proving `usermod` can create multiple subuid/subgid ranges for one user in a single invocation, while leaving core account DB files consistent with expected snapshots.

**Important Symbols / Configuration**
- `set -e`: fail-fast on any command error.
- Shared framework imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup on failure.
- Core command under test:
  - `usermod -v 101000-101500 -w 100000-100501 -w 101000-101501 -w 102000-102500 -v 100000-100500 foo`
  - Uses multiple `-v` (subuid ranges) and `-w` (subgid ranges), intentionally out of order.
- Validation:
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid` against fixture outputs.

**Dependencies**
- Runtime tools: `sh`, `usermod`, Perl compare script.
- Test harness functions from shared `common/` scripts.
- Expected-data files under `config/etc/*` and `data/{subgid,subuid}`.

**Integration Role**
- Part of shadow’s subids regression suite; guards behavior when adding multiple ranges and verifies no collateral mutation of unrelated auth/group files.

**Risks**
- Hard-coded numeric ranges assume deterministic merge/order semantics in `/etc/subuid` and `/etc/subgid`; behavior differences across versions could make this brittle.
- Test checks full-file equality, so harmless formatting/order changes may cause failures.
- Uses real `/etc/*` paths in test environment; correctness depends on harness isolation/chroot/container safety.

**Study Notes**
- Good reference for expected CLI semantics when repeating `-v`/`-w`.
- The test’s strongest value is combined verification: subid creation plus invariance of passwd/group/shadow/gshadow.

