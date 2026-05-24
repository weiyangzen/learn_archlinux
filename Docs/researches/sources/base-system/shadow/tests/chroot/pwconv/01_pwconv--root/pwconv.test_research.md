# Research: sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/pwconv.test

Source group: `group-004734-70755ee301ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/config.txt`

- **Purpose**
  - Documents the test fixture scenario for a `pwconv --root` chroot conversion case: known passwords and intentionally inconsistent group/gshadow membership/admin mappings for `foo`.

- **Important symbols/configuration**
  - Password hints (comments): `rootF00barbaz`, `myuserF00barbaz` (used as fixture expectations, not executable config).
  - Group-state matrix for `foo`:
    - `users`: only in `/etc/group`
    - `tty`: only in `/etc/gshadow`
    - `floppy`: normal group membership
    - `disk`: admin only
    - `fax`: admin + member
    - `cdrom`: admin + member only in `/etc/gshadow`
  - This indicates edge-case coverage for mismatched `/etc/group` vs `/etc/gshadow`.

- **Dependencies**
  - Consumed indirectly by test setup scripts (`change_config`/fixture prep) in surrounding harness.
  - Relies on shadow-utils semantics for reconciling account/group files during conversion workflows.

- **Integration role**
  - Serves as human-readable fixture spec to explain why expected output files differ between host and chroot after `pwconv`.

- **Risks**
  - Drift risk: comments can become stale if fixture files under `config/`, `config_chroot/`, or `data/` change without updating this note.
  - Ambiguity risk: phrasing “only in …” assumes reader understands host vs chroot file sets.

- **Study notes**
  - Treat this file as scenario documentation, then verify true expectations in compared files (`data/*`, `config_chroot/*`) and `compare_file.pl` checks.

---

## `sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/pwconv.test`

- **Purpose**
  - End-to-end shell test validating that `pwconv --root <chroot>` updates only chroot account files correctly, leaving host config unchanged.

- **Important symbols/configuration**
  - `set -e`: fail-fast behavior.
  - Harness imports:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle functions:
    - `save_config`, `change_config`, `prepare_chroot`, `clean_chroot`, `restore_config`
  - Failure trap:
    - `trap 'log_status ... "FAILURE"; clean_chroot; restore_config' 0`
  - Core command:
    - `pwconv --root $PWD/tmp/root`
  - Assertions via `../../../common/compare_file.pl`:
    - Host `/etc/passwd|group|shadow|gshadow` must match `config/etc/*`
    - Chroot files must match expected fixtures:
      - `tmp/root/etc/passwd` vs `data/passwd`
      - `tmp/root/etc/group` vs `config_chroot/etc/group`
      - `tmp/root/etc/shadow` vs `data/shadow`
      - `tmp/root/etc/gshadow` vs `config_chroot/etc/gshadow`
  - Cleanup removes lock/backup artifacts in chroot (`.pwd.lock`, `passwd-`, `shadow`), then final success logging and trap disable.

- **Dependencies**
  - External binary: `pwconv` (shadow-utils).
  - Perl comparator: `compare_file.pl`.
  - Shared test harness shell libraries (`common/config.sh`, `common/log.sh`).
  - Fixture directories: `config/`, `config_chroot/`, `data/`, and runtime `tmp/root`.

- **Integration role**
  - Regression guard for chroot-safe behavior in `pwconv`: confirms isolation boundary (host untouched) plus deterministic chroot output.

- **Risks**
  - Environment sensitivity: touches `/etc/*` through harness; requires strict isolation/restore to avoid host contamination.
  - Trap only on `EXIT` (`0`), so correctness depends heavily on helper idempotency.
  - Explicit `rm` of `tmp/root/etc/shadow` after checks may hide post-test forensic state if debugging failures later.

- **Study notes**
  - Key invariant: host `/etc/*` comparisons happen *after* `pwconv --root`, proving non-chroot files were not mutated.
  - To extend coverage, pair this with tests for error paths (missing chroot files, permissions, lock contention).

