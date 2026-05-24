# Research: sources/base-system/shadow/tests/usertools/36_usermod_change_uid+move_homedir_other_device/usermod.test

Source group: `group-007450-6f17939b9ecb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/36_usermod_change_uid+move_homedir_other_device/config.txt`

**Purpose**
- Declares the test precondition user state: `foo` exists with UID `1000` and home `/home/foo`.

**Important symbols/configuration**
- Human-readable fixture line: `user foo exists, UID 1000, home directory: /home/foo`.
- Acts as scenario metadata for this test case directory.

**Dependencies**
- Depends on the surrounding shadow test harness interpretation of `config.txt` conventions (not shown here).

**Integration role**
- Documents/anchors initial account state expected before `usermod.test` runs.

**Risks**
- If actual environment diverges from this declared state, test failures may look like `usermod` regressions but are setup issues.

**Study notes**
- Treat this as declarative input/context, not executable logic.

---

## FILE: `sources/base-system/shadow/tests/usertools/36_usermod_change_uid+move_homedir_other_device/usermod.test`

**Purpose**
- Validates `usermod -m -d ... -u ...` behavior when:
  1. changing UID (`1000 -> 1001`), and
  2. moving home across a different device boundary (simulated via bind mount),
  3. preserving/changing ownership correctly for varied file types.

**Important symbols/configuration**
- Harness imports:
  - `../../common/config.sh` (config save/restore + mutation helpers),
  - `../../common/log.sh` (`log_start`, `log_status`).
- Setup artifacts under `/home/foo`:
  - regular file `toto`,
  - hardlink `.tata`,
  - symlink `tutu`,
  - char device `null` via `mknod`.
- Cross-device simulation:
  - `mount --bind /home /tmp/home`,
  - run `usermod -m -d /tmp/home/foo2 -u 1001 foo`,
  - then assert resulting real path `/home/foo2` (because `/tmp/home` is bind-mounted `/home`).
- Validation points:
  - `/etc/passwd` compared to `data/passwd`,
  - `/etc/group`, `/etc/shadow`, `/etc/gshadow` compared to fixture files,
  - old home removed, new home exists,
  - `stat` output diffed against `data/home_ls-a`.
- Cleanup and failure trap:
  - always restore config, remove test dirs, unmount bind mount.

**Dependencies**
- System tools: `usermod`, `mount`, `umount`, `mknod`, `stat`, `diff`, `test`, `chown`.
- Perl helper: `../../common/compare_file.pl`.
- Fixture files in `data/` and `config/etc/`.
- Requires privileged execution (mount, mknod, account modification).

**Integration role**
- Regression test in shadow’s `usertools` suite for filesystem/account consistency during UID+home migration across mount boundaries.

**Risks**
- Environment-coupled: requires root-like privileges and mount support.
- Cleanup fragility: failure before mount/dir creation may still run `umount /tmp/home` and `rmdir /tmp/home`.
- Uses absolute paths (`/home`, `/tmp/home`) that may conflict in constrained CI/container setups.
- Behavior around special files/symlinks/hardlinks is sensitive to platform/filesystem semantics.

**Study notes**
- Key insight is the bind-mount trick to force a “different device” path while still verifying final content under `/home/foo2`.
- `stat --printf "%A %u:%g %N\n"` snapshots permission/ownership/link targets; this is central to ownership-migration verification.

