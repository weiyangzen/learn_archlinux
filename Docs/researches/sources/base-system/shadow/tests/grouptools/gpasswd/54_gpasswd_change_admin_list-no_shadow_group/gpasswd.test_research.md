# Research: sources/base-system/shadow/tests/grouptools/gpasswd/54_gpasswd_change_admin_list-no_shadow_group/gpasswd.test

Source group: `group-005950-b065ee717c2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/54_gpasswd_change_admin_list-no_shadow_group/config.txt`

**Purpose**
- Describes the fixture state for a `gpasswd` test where target group metadata is inconsistent between `/etc/group` and `/etc/gshadow`.
- Focus case: changing admin list for group `users` when no corresponding shadow-group entry exists.

**Important symbols / configuration**
- Accounts and passwords are documented as test assumptions (`root`, `myuser`), with note that testsuite password is not set.
- User `foo` has mixed membership/admin states across groups:
- `users`: only in `/etc/group`
- `tty`: only in `/etc/gshadow`
- `floppy`: regular membership
- `disk`: admin
- `fax`: admin + member
- `cdrom`: admin + member, only in `/etc/gshadow`
- This deliberately creates split-brain group/gshadow coverage for edge-case validation.

**Dependencies**
- Consumed by surrounding test harness files (`change_config` fixture setup in common scripts).
- Relies on shadow suite test infrastructure to materialize these states into `/etc/*` files.

**Integration role**
- Acts as the behavioral contract for initial identity/group topology before invoking `gpasswd -A`.

**Risks**
- If fixture application differs from documented state, test may pass/fail for wrong reason.
- “only in /etc/group” vs “only in /etc/gshadow” conditions are fragile and sensitive to distro defaults/tools that auto-sync files.

**Study notes**
- Key learning target is how `gpasswd` reconciles/creates admin entries when group exists without shadow-group peer.
- This fixture is intentionally asymmetric; keep that asymmetry in mind when interpreting expected outputs.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/54_gpasswd_change_admin_list-no_shadow_group/gpasswd.test`

**Purpose**
- End-to-end regression test: verifies `gpasswd` can set admins (`-A foo`) for `users` even when no shadow-group entry initially exists.

**Important symbols / configuration**
- `set -e`: immediate failure on command errors.
- Sources shared helpers:
- `../../../common/config.sh` (fixture save/apply/restore)
- `../../../common/log.sh` (logging/status)
- Test flow:
1. `save_config`
2. `trap ... restore_config` on exit/failure
3. `change_config` to apply fixture
4. Run `gpasswd -A foo users`
5. Compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against expected files
6. Mark success and restore config

**Dependencies**
- External command: `gpasswd`.
- Perl comparator: `../../../common/compare_file.pl`.
- Expected data files:
- `config/etc/passwd`
- `config/etc/group`
- `config/etc/shadow`
- `data/gshadow`

**Integration role**
- Part of Shadow’s grouptools test matrix; validates correctness and side effects across all account databases, not just gshadow.
- Confirms no unintended changes in passwd/shadow/group while ensuring gshadow output matches expectation.

**Risks**
- Runs against real `/etc/*` paths; unsafe outside isolated test environment.
- Trap is reset at end; unexpected early interruptions outside shell trap semantics could leave config dirty.
- Strict file equality checks can be brittle if environment injects formatting/order differences.

**Study notes**
- Test intent is narrow but robust: one command, four invariance checks plus one targeted mutation check.
- The explicit comparisons of unchanged files are as important as the changed `gshadow` assertion.

