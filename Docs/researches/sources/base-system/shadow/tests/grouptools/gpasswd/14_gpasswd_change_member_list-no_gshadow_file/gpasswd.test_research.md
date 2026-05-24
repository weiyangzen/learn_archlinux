# Research: sources/base-system/shadow/tests/grouptools/gpasswd/14_gpasswd_change_member_list-no_gshadow_file/gpasswd.test

Source group: `group-005798-8d10743fb19f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/14_gpasswd_change_member_list-no_gshadow_file/config.txt`

**Purpose**
- Scenario fixture notes for a `gpasswd` test case where group membership is edited while `/etc/gshadow` is missing.

**Important symbols / configuration**
- Commented credentials:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- State note: `user foo, in group users`.

**Dependencies**
- Indirectly depends on the test harness consuming this setup context (no executable logic in this file).

**Integration role**
- Documents the initial account/group state expected by the paired shell test.
- Helps interpret expected diff outcomes in `/etc/group`.

**Risks**
- Purely human-readable; not machine-enforced.
- Credential comments can become stale relative to real fixture state.

**Study notes**
- The key precondition is membership in `users`; this aligns with the test intent of clearing member list (`-M ""`).

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/14_gpasswd_change_member_list-no_gshadow_file/gpasswd.test`

**Purpose**
- Regression/behavior test: verify `gpasswd -M "" users` works when `/etc/gshadow` does not exist, and correctly updates only intended files.

**Important symbols / configuration**
- `set -e`: abort on first command failure.
- Harness imports:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0`
- Core action:
  - `rm -f /etc/gshadow`
  - `gpasswd -M "" users`
- Assertions via `compare_file.pl`:
  - `/etc/passwd` matches `config/etc/passwd`
  - `/etc/group` matches `data/group`
  - `/etc/shadow` matches `config/etc/shadow`
  - `/etc/gshadow` must be absent (`test ! -f /etc/gshadow`)

**Dependencies**
- System tools: `sh`, `rm`, `test`, `gpasswd`.
- Local test utilities/scripts: `config.sh`, `log.sh`, `compare_file.pl`.
- Fixture files: `config/etc/passwd`, `config/etc/shadow`, `data/group`.

**Integration role**
- Part of Shadow’s grouptools test suite; validates behavior under degraded state (missing gshadow DB) and guards against unintended writes to passwd/shadow.

**Risks**
- Destructive to `/etc/*`; requires isolated test environment (container/chroot/VM) and proper harness restore.
- Assumes deterministic file formatting/content for byte/line comparison.
- `trap ... 0` and `echo -n` behavior can vary across shells, though typically fine in this suite context.

**Study notes**
- Test title says “(2 -> 0 groups)” while command clears members of one group; likely wording inherited from broader scenario naming.
- Strong signal: expected behavior is *do not recreate `/etc/gshadow`* in this path.

