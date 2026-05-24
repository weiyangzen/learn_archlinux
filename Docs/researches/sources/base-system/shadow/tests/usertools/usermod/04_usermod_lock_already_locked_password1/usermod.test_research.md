# Research: sources/base-system/shadow/tests/usertools/usermod/04_usermod_lock_already_locked_password1/usermod.test

Source group: `group-008029-5147a426643b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — pre-test account fixture

**Purpose**
- Declares the minimal account state required before running the test: users `foo` (UID 1000) and `foo2` (UID 1001) must exist.

**Important symbols/configuration**
- `user foo exists, UID 1000`
- `user foo2 exists, UID 1001`

**Dependencies**
- Consumed by the surrounding shadow test harness to provision/verify local account state before `usermod.test`.

**Integration role**
- Establishes deterministic identity inputs so the lock operation in the paired test can target `foo` reliably.

**Risks**
- UID assumptions can collide with host/container defaults if isolation is weak.
- Missing/incorrect fixture interpretation would invalidate the behavioral assertion in `usermod.test`.

**Study notes**
- Confirm where this fixture is parsed in the harness and whether UID allocation is strict vs best-effort.

---

## `usermod.test` — regression test for locking an already-locked password

**Purpose**
- Verifies `usermod -L foo` succeeds even when `foo`’s password is already locked (non-failure/idempotent lock behavior).

**Important symbols/configuration**
- `set -e`: abort on command failure.
- Sources:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Harness flow:
  - `log_start`, `save_config`, `change_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup on exit
  - `usermod -L foo`
  - File integrity checks via `compare_file.pl` against expected `config/etc/{passwd,group,shadow,gshadow}`
  - On success: `log_status ... "SUCCESS"`, `restore_config`, clear trap.

**Dependencies**
- System utilities: `sh`, `usermod`.
- Test-common helpers (`config.sh`, `log.sh`, `compare_file.pl`).
- Expected baseline files under `config/etc/*`.

**Integration role**
- Part of shadow’s usermod tool tests; specifically guards behavior of lock operation idempotency and ensures no unintended mutations in account databases.

**Risks**
- Compares full account files, so unrelated ambient changes can fail test if environment isn’t isolated.
- `set -e` + trap means any helper failure is treated as core test failure (good for strictness, noisy for flaky envs).
- Assumes prior fixture already has `foo` in locked state; if not, test still may pass but semantics differ.

**Study notes**
- Verify expected `config/etc/shadow` state actually represents “already locked” before running `usermod -L`.
- Check whether `compare_file.pl` normalizes formatting/order; if not, portability across distros may be limited.

