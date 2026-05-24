# Research: sources/base-system/shadow/tests/crypt/login.defs_none/02_chgpasswd.test

Source group: `group-005165-507008cfd468`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_none/01_chpasswd.test`

**Purpose**
- End-to-end regression test for `chpasswd` in the `login.defs_none` scenario.
- Verifies that setting a password for existing user `nobody` updates only expected account DB files.

**Important symbols / configuration**
- `set -e`: abort on first failing command.
- `save_config`, `change_config`, `restore_config` from `../../common/config.sh`: test fixture setup/teardown for system account files.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: fail-safe cleanup on script exit.
- `echo nobody:test | chpasswd`: action under test.
- `../../common/compare_file.pl`: golden-file comparison against `/etc/{passwd,group,shadow,gshadow}`.
- Expected changed file: `01_chpasswd/shadow`; other expected files come from `config/etc/*`.

**Dependencies**
- Shell runtime (`/bin/sh`), `chpasswd`, Perl compare helper.
- Common harness scripts: `../../common/config.sh`, `../../common/log.sh`.
- Fixture files under `config/etc/` and `01_chpasswd/`.

**Integration role**
- Part of Shadow test suite coverage for crypt/account DB mutation behavior when `login.defs` is absent/neutral (inferred from path name).
- Ensures deterministic file-level output, not just command exit status.

**Risks / edge considerations**
- Tests write to real `/etc/*` paths (mitigated by harness swapping/restoring); unsafe if harness isolation breaks.
- Uses cleartext password in pipeline (fine for test data but sensitive pattern in non-test code).
- `trap ... 0` semantics are shell-dependent; likely intended POSIX-ish `EXIT` behavior.

**Study notes**
- This case expects only `/etc/shadow` differences; passwd/group/gshadow should remain fixture-equal.
- Good reference for how Shadow tests structure setup, action, and strict file diff assertions.

---

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_none/02_chgpasswd.test`

**Purpose**
- End-to-end regression test for `chgpasswd` group-password update in the same `login.defs_none` profile.
- Confirms group password change for `nogroup` affects only expected DB file(s).

**Important symbols / configuration**
- Same harness pattern: `set -e`, `save_config`, `change_config`, `restore_config`, failure trap, and log start/status.
- `echo nogroup:test | chgpasswd`: action under test.
- File assertions with `compare_file.pl`:
  - `config/etc/passwd`, `config/etc/group`, `config/etc/shadow` unchanged.
  - `02_chgpasswd/gshadow` expected changed output.

**Dependencies**
- Shell runtime, `chgpasswd`, Perl compare helper.
- Shared harness scripts and per-test golden fixtures.

**Integration role**
- Complements `01_chpasswd.test` by covering group password path (`/etc/gshadow`) rather than user password path (`/etc/shadow`).
- Reinforces file-scoped correctness for crypt-related tools under identical environment setup.

**Risks / edge considerations**
- Same `/etc/*` mutation risk if config isolation/restore fails.
- Assumes fixture user/group names (`nobody`, `nogroup`) exist in prepared test config.
- Golden-file diffs can be brittle if timestamp/format behavior changes across tool versions.

**Study notes**
- Useful pair with `01_chpasswd.test` to compare user vs group password update flows.
- Demonstrates consistent harness contract: mutate one DB, assert others are byte-for-byte stable.

