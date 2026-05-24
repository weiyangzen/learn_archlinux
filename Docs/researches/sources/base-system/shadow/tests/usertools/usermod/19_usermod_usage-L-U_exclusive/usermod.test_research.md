# Research: sources/base-system/shadow/tests/usertools/usermod/19_usermod_usage-L-U_exclusive/usermod.test

Source group: `group-008086-6376afad3b2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/19_usermod_usage-L-U_exclusive/config.txt`

**Purpose**
- Declares the synthetic account/group state used by this test scenario for `usermod` option validation.

**Important Symbols / Configuration**
- Comments document known passwords (`root`, `myuser`) and explicitly note no testsuite password setup.
- User/group fixtures for `foo` include intentionally irregular membership/admin mappings:
  - Membership only in `/etc/group` (`users`)
  - Membership only in `/etc/gshadow` (`tty`)
  - Normal membership (`floppy`)
  - Group admin only (`disk`)
  - Admin + member (`fax`)
  - Admin + member only in `/etc/gshadow` (`cdrom`)

**Dependencies**
- Consumed indirectly by test harness setup (`save_config` / `change_config`) to materialize `config/etc/*` expected baselines.

**Integration Role**
- Provides baseline identity database content so the test can assert that a failed `usermod -L -U foo` call performs no mutations across passwd/group/shadow/gshadow.

**Risks**
- Fixture has asymmetric `/etc/group` vs `/etc/gshadow` entries; if harness assumptions change, comparisons may fail for reasons unrelated to `-L/-U` exclusivity.
- Password comments may become stale if upstream defaults change.

**Study Notes**
- This fixture is designed to catch unintended side effects broadly, not just password-lock fields, by using diverse group-admin/member edge states.

---

### `sources/base-system/shadow/tests/usertools/usermod/19_usermod_usage-L-U_exclusive/usermod.test`

**Purpose**
- Verifies `usermod` rejects simultaneous `-L` (lock) and `-U` (unlock), returns usage error status, and leaves account databases unchanged.

**Important Symbols / Configuration**
- `set -e`: fail-fast behavior.
- Harness includes:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap '...FAILURE...restore_config' 0` for cleanup-on-exit
- Core assertion path:
  - `usermod -L -U foo 2>tmp/usage.out` must fail
  - Captures `$status`; requires `status == 2`
  - `diff -au data/usage.out tmp/usage.out` validates exact usage/error text
- Invariance checks:
  - `compare_file.pl` against `config/etc/passwd`, `group`, `shadow`, `gshadow`

**Dependencies**
- External command under test: `usermod`
- Test framework scripts and Perl comparator:
  - `common/config.sh`, `common/log.sh`, `common/compare_file.pl`
- Golden file: `data/usage.out`
- Temporary output path: `tmp/usage.out`

**Integration Role**
- Negative CLI-usage test within shadow’s `usertools/usermod` suite; enforces option mutual exclusivity contract and no-write-on-usage-error behavior.

**Risks**
- Exact `diff` against usage text is brittle across localization, formatting, or upstream wording changes.
- Assumes exit code `2` is stable for this usage error.
- Relies on cleanup and tmp path correctness; partial failures could leave artifacts if environment differs.

**Study Notes**
- Good pattern for argument-validation tests: assert error code + stderr + full file invariants.
- Trap is reset (`trap '' 0`) after success, preventing false failure logging at normal exit.

