# Research: sources/base-system/shadow/tests/usertools/usermod/35_usermod-f_no_shadow_entry/usermod.test

Source group: `group-008150-43a99a873b42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/usermod/35_usermod-f_no_shadow_entry/config.txt`

**Purpose**
Defines the initial account fixtures for this test case: two existing users (`foo` UID 1000, `foo2` UID 1001).

**Important symbols/configuration**
- `foo` is the mutation target in the test (`usermod -f 42 foo`).
- Presence of `foo2` suggests baseline multi-user context and helps detect unintended side effects.

**Dependencies**
- Consumed by the surrounding test harness (via `change_config`/fixture setup from shared scripts).
- Implicitly depends on test tooling that materializes these users in passwd/shadow state.

**Integration role**
Acts as the precondition contract for `35_usermod-f_no_shadow_entry`: user exists in account DB before inactive-days update is attempted.

**Risks**
- If fixture application differs across environments, UID/account assumptions may drift.
- Minimal fixture text leaves exact shadow pre-state implicit; behavior depends on harness defaults.

**Study notes**
- Verify how `config.txt` is parsed in shared test infra to confirm whether shadow entries are intentionally absent for `foo`.
- Cross-check expected `/etc/shadow` delta in `data/shadow` for exact created entry format.

---

## `sources/base-system/shadow/tests/usertools/usermod/35_usermod-f_no_shadow_entry/usermod.test`

**Purpose**
End-to-end regression test that `usermod -f 42 foo` can set inactive days by creating a shadow entry when one is missing.

**Important symbols/configuration**
- `set -e`: fail fast on command errors.
- Shared libs:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- Lifecycle:
  - `save_config` before mutation.
  - `trap ... restore_config` on exit/failure.
  - `change_config` applies test fixtures.
- Core action:
  - `usermod -f 42 foo`
- Assertions via `compare_file.pl`:
  - `/etc/passwd` matches `config/etc/passwd`
  - `/etc/group` matches `config/etc/group`
  - `/etc/shadow` matches `data/shadow`
  - `/etc/gshadow` matches `config/etc/gshadow`

**Dependencies**
- System tool: `usermod` from shadow suite.
- Perl comparator: `../../../common/compare_file.pl`.
- Common harness functions in `config.sh` and `log.sh`.
- Requires writable system account DB test sandbox (or isolated test root configured by harness).

**Integration role**
Validates a specific usermod behavior contract and checks non-target files remain stable, preventing regressions in account/group metadata handling.

**Risks**
- Test is tightly coupled to exact file content/order in expected fixtures; harmless formatting/order changes can fail it.
- Requires controlled environment; running against real host `/etc/*` without proper isolation is dangerous.
- Failure diagnostics are coarse unless `compare_file.pl` output is detailed.

**Study notes**
- Inspect `data/shadow` to confirm the precise expected shadow line for `foo` after `-f 42`.
- Review `common/config.sh` to understand isolation strategy (`chroot`, temp root, bind mounts, etc.).
- Confirm whether `foo2` is used only as side-effect sentinel or for deterministic ordering in expected files.

