# Research: sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/usermod.test

Source group: `group-008216-8bdfb0bffcc1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/config.txt`

**Purpose**
- Declares precondition for the test: `user foo exists`.

**Important symbols/configuration**
- Single fixture line `user foo exists` appears to be consumed by the shared test harness to seed account state before running `usermod.test`.

**Dependencies**
- Indirect dependency on the shadow test framework’s config parser (not shown here) that interprets this declarative setup line.

**Integration role**
- Provides the minimal identity baseline required by the scenario: moving `foo`’s home and changing primary group ID.

**Risks**
- If harness parsing rules change, this terse declaration could silently stop provisioning `foo`, causing downstream failures in `chown`/`usermod`.
- Assumes UID/GID/user namespace state is controllable in the test environment.

**Study notes**
- This file is intentionally minimal; the behavioral assertions live in `usermod.test`.
- Useful as a quick indicator that the test is stateful and depends on an existing local account fixture.

---

## FILE: `sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/usermod.test`

**Purpose**
- End-to-end regression test that `usermod -m -d /home/foo2 -g 1001 foo` correctly:
  - updates account databases,
  - moves home directory content,
  - and preserves expected ownership/permission outcomes.

**Important symbols/configuration**
- `set -e`: fail fast on command errors.
- Sourced helpers: `../../../common/config.sh`, `../../../common/log.sh`.
- Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- Cleanup trap on exit:
  - failure status logging,
  - config restoration,
  - forced cleanup of `/home/foo` and `/home/foo2`.
- Golden-file checks:
  - `data/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`
- Filesystem/content assertion:
  - `stat --printf "%A %U:%G %N\n" ... | sort > tmp/home_ls-a`
  - compared with `data/home_ls-a` via `diff -rauN`.

**Dependencies**
- Requires root-level ability to edit `/etc/{passwd,group,shadow,gshadow}` and run `usermod`.
- Requires test fixtures under `data/` and `config/etc/`.
- Uses Perl helper `../../../common/compare_file.pl`.
- Depends on GNU-style `stat --printf` behavior.

**Integration role**
- Validates interaction between `usermod` account metadata changes and filesystem migration semantics (`-m` + `-d` + `-g`) in the broader shadow usertools test suite.
- Acts as a guard against regressions where account files update but home directory move/ownership is wrong (or vice versa).

**Risks**
- Hardcoded paths `/home/foo` and `/home/foo2` can collide with real host state if isolation is weak.
- Hardcoded target GID `1001` may be environment-sensitive if conflicting group mappings exist.
- `stat` output can vary across platforms/locales; golden snapshot comparisons may be brittle outside expected CI environment.
- Dotfile glob `/home/foo2/.*` can include `.` and `..`; redirected stderr masks some noise but still relies on shell/stat behavior.

**Study notes**
- Test sequencing is clear: arrange fixture → run `usermod` → validate system files → validate filesystem move → cleanup.
- Strong signal that correctness is defined both in NSS database mutation and on-disk home content state.
- Trap handling is robust: default trap marks failure unless explicitly cleared at successful end.

