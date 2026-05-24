# Research: sources/base-system/shadow/tests/usertools/14_usermod_move_homedir_other_device/usermod.test

Source group: `group-007362-1417547a543d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/14_usermod_move_homedir_other_device/config.txt`

- **Purpose**: Test fixture declaration for this case’s account state.
- **Important symbols/config**:
  - Commented credential notes for `root` and `myuser` (documentation only in this file view).
  - Fixture line: `user foo, in group users`.
- **Dependencies**:
  - Consumed indirectly by the shadow test harness/config tooling (via common test framework scripts used by `usermod.test`).
- **Integration role**:
  - Establishes the presence of `foo` so `usermod -m -d ... foo` can run in the test.
- **Risks**:
  - Plaintext password strings are present as comments; low runtime impact here, but sensitive if reused outside isolated test context.
  - Very minimal fixture means behavior depends on default harness assumptions not shown in this file.
- **Study notes**:
  - This file is declarative and intentionally small; the behavioral assertions live in the `.test` script and expected `data/*` artifacts.

## `sources/base-system/shadow/tests/usertools/14_usermod_move_homedir_other_device/usermod.test`

- **Purpose**: Regression/behavior test that `usermod -m -d` moves a home directory through a different mount path while preserving links/special files.
- **Important symbols/config**:
  - `set -e` for fail-fast execution.
  - Framework hooks: `. ../../common/config.sh`, `. ../../common/log.sh`, `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Exit trap does cleanup + failure log by default; disabled at success end with `trap '' 0`.
  - Test data setup under `/home/foo`:
    - regular file `toto`
    - hard link `.tata`
    - symlink `tutu`
    - char device `null` (`mknod ... c 1 3`)
    - ownership `foo:foo`
  - `mount --bind /home /tmp/home` to create alternate mount path.
  - Action under test: `usermod -m -d /tmp/home/foo2 foo`.
  - Verification:
    - `/etc/{passwd,group,shadow,gshadow}` against expected files via `../../common/compare_file.pl`
    - old home removed (`/home/foo` absent), new home present (`/home/foo2` exists)
    - directory content/metadata snapshot using `stat --printf "%A %U:%G %N\n"` and diff to `data/home_ls-a`.
- **Dependencies**:
  - Root privileges (mount, mknod, chown, usermod, touching `/etc/*` state).
  - Linux mount bind support and `stat --printf` behavior.
  - Perl helper `compare_file.pl` and expected fixture files under `config/` and `data/`.
- **Integration role**:
  - Part of shadow’s `usertools` suite; validates correctness of home migration semantics when path implies cross-mount behavior.
- **Risks**:
  - Environment-coupled: requires privileged test runner and mutable system account files.
  - `stat`/glob output can be platform-sensitive (`.*` expansion, symlink display format), so expected output is tightly coupled to tool versions.
  - Cleanup trap runs unconditional commands; partial setup failures may still attempt `umount`/`rmdir`.
- **Study notes**:
  - The key invariant is not only path relocation but preservation of file types and link characteristics after move/copy logic.
  - `mount --bind` + target under `/tmp/home/...` is central to simulating “other device” path handling without a separate physical filesystem.

