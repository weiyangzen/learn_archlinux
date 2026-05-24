# Research: sources/base-system/shadow/tests/failures/chage/03_chage_openRW_shadow_failure/config.txt

Source group: `group-005178-baf26c5eaf9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/chage/03_chage_openRW_shadow_failure/chage.test`

**Purpose**
- Negative test for `chage`: verifies behavior when `/etc/shadow` cannot be opened read-write.
- Confirms `chage` exits with status `1`, prints expected error text, and does not modify account databases.

**Important symbols / configuration**
- `set -e`: fail fast on unexpected command errors.
- `trap '... restore_config; chmod g+s /usr/bin/chage' 0`: cleanup on exit (success or failure), including restoring SGID bit.
- `save_config`, `change_config`, `restore_config`: imported helpers to snapshot/mutate/restore system files for isolated testing.
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/shadow`
- Expected outputs/assertions:
  - exit code captured in `status`, must equal `1`.
  - stderr compared with `diff -au data/chage.err tmp/chage.err`.
  - file integrity checks via `../../../common/compare_file.pl` for `passwd/group/shadow/gshadow`.

**Dependencies**
- Shared test libs: `../../../common/config.sh`, `../../../common/log.sh`.
- Injected preload library: `../../../common/open_RDWR_failure.so`.
- Comparator utility: `../../../common/compare_file.pl`.
- Golden error file: `data/chage.err`.
- Runtime assumptions: `/usr/bin/chage` exists and permissions can be changed.

**Integration role**
- Part of `shadow` failure-path tests (`tests/failures/chage/...`).
- Validates robustness and safety guarantees under low-level open failure, not just functional success paths.

**Risks / fragility**
- Directly mutates `/usr/bin/chage` SGID bit; interrupted runs could leave wrong permissions if cleanup is bypassed.
- Requires privilege and writable system state; unsuitable for unprivileged or container-restricted environments.
- Relies on exact stderr text (`diff`), making test sensitive to message wording/localization changes.
- `set -e` plus manual `&& exit 1 || { status=$?; }` pattern is subtle; maintenance mistakes could break status capture.

**Study notes**
- This test demonstrates a classic fault-injection pattern using `LD_PRELOAD` to force syscall-level failures.
- It checks both user-facing error reporting and non-corruption of critical auth files, which is the key security property.

---

### FILE: `sources/base-system/shadow/tests/failures/chage/03_chage_openRW_shadow_failure/config.txt`

**Purpose**
- Minimal test fixture input for the scenario; defines one group entry.

**Important symbols / configuration**
- `group foo, GID 1000`: likely consumed by `change_config`/fixture builder to prepare `/etc/group` test state.

**Dependencies**
- Indirect dependency on common config tooling that parses this file format.

**Integration role**
- Supplies deterministic baseline data so file-compare assertions in `chage.test` can verify no unintended changes.

**Risks / fragility**
- Custom mini-format is parser-dependent; unclear schema without common scripts.
- Sparse fixture means behavior for richer group/user configurations is not covered here.

**Study notes**
- Keep this fixture synchronized with expected `config/etc/*` snapshots; mismatch can cause false failures unrelated to `chage` logic.

