# Research: sources/base-system/shadow/tests/usertools/06_userdel_del_from_gshadow_members/userdel.test

Source group: `group-007330-d653c739d805`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/06_userdel_del_from_gshadow_members/config.txt`

- **Purpose**: Declares the initial test fixture condition: user `foo` appears as a member of group `users` in `/etc/gshadow` (and specifically “according to /etc/gshadow only”).
- **Important symbols/config**:  
  - `user foo`  
  - `group users`  
  - Scope note implies membership is tracked via `/etc/gshadow` for this scenario.
- **Dependencies**: Consumed by the shared test harness logic (`common/config.sh` path in sibling test script suggests this file feeds environment setup).
- **Integration role**: Provides scenario metadata/inputs so the `userdel` test can validate cleanup of gshadow member lists after deleting `foo`.
- **Risks**: Wording is minimal; if harness parsing is strict, format changes could break setup. Meaning of “only” depends on harness behavior not shown here.
- **Study notes**: Cross-check how `change_config` reads this file and whether it mutates only `/etc/gshadow` or multiple account DB files.

---

### FILE: `sources/base-system/shadow/tests/usertools/06_userdel_del_from_gshadow_members/userdel.test`

- **Purpose**: End-to-end regression test verifying `userdel foo` removes `foo` from account databases, especially `/etc/gshadow` member lists.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: shared fixture + logging helpers.
  - `save_config`, `change_config`, `restore_config`: test environment lifecycle.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup + failure logging on exit unless cleared.
  - `userdel foo`: operation under test.
  - `../../common/compare_file.pl data/{passwd,group,shadow,gshadow} /etc/{...}`: golden-file assertions.
- **Dependencies**:
  - Shell environment with `userdel`.
  - Writable system-style account files (`/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`) in the test context.
  - Shared `common` scripts and Perl comparator.
  - Expected outputs under local `data/`.
- **Integration role**: One case in shadow’s `usertools` suite validating post-delete consistency across all account DB files, with explicit gshadow verification tied to this scenario.
- **Risks**:
  - Strong dependence on harness isolation; unsafe outside sandbox/chroot because it targets `/etc/*`.
  - `trap ... 0` catches all exits; logic relies on explicit `trap '' 0` at success path.
  - Assumes deterministic ordering/format in generated files for direct file comparison.
- **Study notes**:
  - Validate whether `change_config` seeds `foo` and group membership exactly as described in `config.txt`.
  - Review `data/gshadow` expected diff to understand exact membership deletion semantics (member list vs admin list handling).

