# Research: sources/base-system/shadow/tests/subids/27_usermod_remove_range_all/usermod.test

Source group: `group-007082-230c2dc2f350`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/27_usermod_remove_range_all/config.txt`

**Purpose**
- Declares the intended account/group state for test user `foo`, including deliberately inconsistent membership/admin data across `/etc/group` vs `/etc/gshadow`.

**Important symbols / configuration**
- `user foo` appears in multiple group relationship modes:
- member in `users` (only in `/etc/group`)
- member in `tty` (only in `/etc/gshadow`)
- member in `floppy`
- admin of `disk`
- admin+member of `fax`
- admin+member of `cdrom` (only in `/etc/gshadow`)

**Dependencies**
- Consumed by the surrounding test harness setup (`change_config`) to seed expected NSS/account files.
- Relies on shadow test framework conventions for generating `/etc/{group,gshadow,...}` fixtures.

**Integration role**
- Provides edge-case group metadata so `usermod` subid-range removal can be validated without breaking unrelated account/group records.

**Risks**
- Cross-file inconsistency is intentional but fragile; if fixture-generation logic changes, expected outcomes may drift.
- Hard to read without knowing harness semantics for “only in …” annotations.

**Study notes**
- This file is mostly scenario specification, not executable logic.
- Key learning: test is ensuring subuid/subgid updates are isolated from complex group/admin mappings.

---

### FILE: `sources/base-system/shadow/tests/subids/27_usermod_remove_range_all/usermod.test`

**Purpose**
- End-to-end regression test: verifies `usermod -V/-W` removes subuid/subgid ranges exactly at boundary values (`100000-109999`) for user `foo`.

**Important symbols / configuration**
- `set -e`: fail-fast behavior.
- `log_start`, `log_status`: standardized test logging.
- `save_config` / `restore_config`: snapshot+rollback of system-like config files.
- `trap '...FAILURE...restore_config' 0`: guarantees cleanup and failure logging on exit.
- Core command: `usermod -V 100000-109999 -W 100000-109999 foo`.
- Validation: `../../common/compare_file.pl` against:
- `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
- `/etc/subgid`, `/etc/subuid`

**Dependencies**
- Shared scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- External binary: `usermod`.
- Expected fixture outputs under `config/etc/*` and `data/{subgid,subuid}`.

**Integration role**
- Part of shadow’s `tests/subids` suite, specifically boundary-match removal behavior.
- Confirms both positive change (subid files) and non-regression on core account DB files.

**Risks**
- Test assumes fixed file formats/order; benign formatting differences could fail comparisons.
- Directly tied to host/tool behavior of `usermod`; environment mismatches can cause flaky outcomes.
- `trap ... 0` with manual `restore_config` at success requires careful maintenance to avoid duplicate/ordering mistakes.

**Study notes**
- Strong example of “mutate then full-state compare” pattern.
- Boundary-focused ranges (`start-end` exact match) are central to what this test proves.

