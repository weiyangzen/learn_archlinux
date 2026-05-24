# Research: sources/base-system/shadow/tests/chroot/chpasswd/01_chpasswd--root_nopam/chpasswd.test

Source group: `group-004667-5b33fc0687e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/chpasswd/01_chpasswd--root_nopam/chpasswd.test`

- **Purpose:** End-to-end test for `chpasswd --root` in a no-PAM chroot scenario, verifying password updates happen inside chroot data (`tmp/root/etc/shadow`) while host account DB files remain unchanged.
- **Important symbols/configuration:**
  - `set -e`: abort on first failing command.
  - `log_start`, `log_status`: test lifecycle logging from `common/log.sh`.
  - `save_config` / `restore_config`, `change_config`, `prepare_chroot`, `clean_chroot`: fixture/chroot orchestration from `common/config.sh`.
  - `trap '...FAILURE...clean_chroot; restore_config' 0`: failure-safe cleanup/status on exit unless cleared.
  - Core command:  
    `echo 'nobody:test\nlp:test2' | chpasswd --root $PWD/tmp/root -c SHA256`
  - Validation uses `../../../common/compare_file.pl` against expected fixture files.
- **Dependencies:**
  - Shell runtime (`/bin/sh`), `chpasswd`, Perl script `compare_file.pl`.
  - Shared test framework scripts under `tests/common/`.
  - Fixture trees: `config/`, `config_chroot/`, `data/`, and generated `tmp/root/`.
- **Integration role:** Acts as a regression guard in shadow’s chroot test matrix for `chpasswd`, specifically checking file-level effects across host vs chroot `/etc/{passwd,group,shadow,gshadow}`.
- **Risks / fragility:**
  - Log message says “change a group” though test changes passwords; wording drift can confuse triage.
  - Hardcoded cleanup of `.pwd.lock` and `shadow-` assumes lock/backup naming conventions.
  - Relies on deterministic hash/output format (`-c SHA256`) and fixture exactness; distro/tooling differences could cause false failures.
- **Study notes:**
  - Host files are explicitly checked unchanged (`config/etc/*` vs `/etc/*`), which is the key safety property of `--root`.
  - Only `shadow` in chroot is expected to differ here; passwd/group/gshadow chroot files are compared to static expected configs.
  - Trap is neutralized at end (`trap '' 0`) only after explicit success path cleanup and restore.

---

### `sources/base-system/shadow/tests/chroot/chpasswd/01_chpasswd--root_nopam/config.txt`

- **Purpose:** Human-readable fixture documentation for this test case’s account/group topology and password assumptions.
- **Important symbols/configuration:**
  - Comments document expected plaintext fixture passwords (“no testsuite password”, root/myuser passwords).
  - Describes user `foo` with intentionally uneven membership/admin presence across `/etc/group` and `/etc/gshadow` (including “only in …” edge cases).
- **Dependencies:** Indirectly tied to fixture generators/parsers in shared test setup; this file itself appears descriptive rather than executable.
- **Integration role:** Provides scenario semantics behind expected files used by comparisons, helping explain why group/gshadow fixtures include asymmetries.
- **Risks / fragility:**
  - If actual fixture files drift from this narrative, documentation can become misleading.
  - Natural-language format is hard to validate automatically.
- **Study notes:**
  - The “only in /etc/group” vs “only in /etc/gshadow” lines suggest this suite intentionally tests tolerance/handling of inconsistent group metadata representations.
  - Useful as context when debugging compare failures in `group`/`gshadow` expectations.

