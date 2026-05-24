# Research: sources/base-system/shadow/tests/grouptools/gpasswd/53_gpasswd_change_admin_list/gpasswd.test

Source group: `group-005946-0414063055d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/53_gpasswd_change_admin_list/config.txt`

**Purpose**
- Defines test fixture assumptions for the `gpasswd` admin-list change scenario.

**Important symbols / configuration**
- Commented credentials indicate expected local accounts/passwords in the test image:
  - `root` password: `rootF00barbaz`
  - `myuser` password: `myuserF00barbaz`
- Declares user/group state: `user foo, in group users`.
- Note `# no testsuite password` suggests this case does not rely on a global testsuite password variable.

**Dependencies**
- Consumed indirectly by shared test harness setup (`change_config` / fixture staging), not executable itself.

**Integration role**
- Provides baseline identity/group context so `gpasswd -A daemon,foo users` can be validated deterministically against expected files.

**Risks**
- If fixture users/groups differ from host or generated config, comparison checks may fail for environment reasons rather than `gpasswd` logic.
- Plaintext password hints are test-only but still sensitive if reused elsewhere.

**Study notes**
- Verify how this text maps into actual staged `/etc/*` files (via common harness scripts) to understand fixture compilation path.


## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/53_gpasswd_change_admin_list/gpasswd.test`

**Purpose**
- End-to-end regression test: verifies `gpasswd` can replace a group’s admin list with two admins (`daemon,foo`) for group `users`.

**Important symbols / configuration**
- `set -e`: fail fast on first command error.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle/harness calls:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core operation:
  - `gpasswd -A daemon,foo users`
- Verification:
  - `compare_file.pl` checks expected vs live:
    - `config/etc/passwd` vs `/etc/passwd`
    - `config/etc/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `data/gshadow` vs `/etc/gshadow`
- Success path logs `SUCCESS`, restores config, clears trap.

**Dependencies**
- External command: `gpasswd`.
- Perl comparator: `../../../common/compare_file.pl`.
- Test framework shell libraries (`config.sh`, `log.sh`).
- Privileged access to modify/read `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Integration role**
- Part of shadow’s grouptools test matrix; validates side effects across all account databases, not just `/etc/gshadow`, ensuring no unintended mutations.

**Risks**
- Host-dependent execution (writes to `/etc/*`) can be destructive if isolation/chroot is not enforced by harness.
- Trap uses `0` (EXIT); if teardown functions fail, environment may remain modified.
- Full-file equality checks can be brittle if unrelated metadata/order differs across distros or pre-test state.

**Study notes**
- Inspect shared `config.sh` to confirm isolation guarantees and how fixture files are injected.
- Compare expected `data/gshadow` content with pre/post admin list semantics to confirm exact field-level change being asserted.

