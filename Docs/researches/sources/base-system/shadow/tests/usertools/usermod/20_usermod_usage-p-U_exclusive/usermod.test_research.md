# Research: sources/base-system/shadow/tests/usertools/usermod/20_usermod_usage-p-U_exclusive/usermod.test

Source group: `group-008090-357dbcb00136`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/usermod/20_usermod_usage-p-U_exclusive/config.txt`

**Purpose**
Defines the fixture state for a `usermod` negative-usage test, especially mixed/inconsistent group membership/admin entries across `/etc/group` and `/etc/gshadow`.

**Important symbols/configuration**
- Password hints in comments:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- Test subject: `user foo`
- Group layout intentionally varied:
  - `users` only in `/etc/group`
  - `tty` only in `/etc/gshadow`
  - `floppy` normal member case
  - `disk` admin-only case
  - `fax` admin+member case
  - `cdrom` admin+member only in `/etc/gshadow`

**Dependencies**
- Consumed by test harness helpers (`change_config`, `restore_config`) to populate `/etc/*` fixture files.
- Paired with expected snapshots under `config/etc/*` used for post-test file integrity checks.

**Integration role**
Provides a nontrivial account/group topology to ensure a failed CLI invocation (`-U` with `-p`) does not mutate passwd/group/shadow/gshadow data regardless of edge membership forms.

**Risks**
- If fixture parsing assumptions change, “only in one file” group cases may become brittle.
- Commented password metadata is easy to drift from actual fixture contents if updated manually.

**Study notes**
This file is primarily about state coverage breadth, not just minimal data setup; it strengthens “no side effects on failure” assertions.

---

## `sources/base-system/shadow/tests/usertools/usermod/20_usermod_usage-p-U_exclusive/usermod.test`

**Purpose**
Validates `usermod` rejects simultaneous `-U` (unlock) and `-p` (set password hash/string) usage, with correct exit code and usage output, and no account DB changes.

**Important symbols/configuration**
- `set -e`: fail-fast script behavior.
- Harness includes:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap '... restore_config' 0` for cleanup on failure
- Core assertion command:
  - `usermod -U -p newpass foo 2>tmp/usage.out` must fail
  - expected `status=2`
- Output check:
  - `diff -au data/usage.out tmp/usage.out`
- State immutability checks:
  - `compare_file.pl` against `config/etc/{passwd,group,shadow,gshadow}`

**Dependencies**
- Shadow test common framework scripts and logging utilities.
- `data/usage.out` expected stderr baseline.
- `tmp/` writable test output path.
- `compare_file.pl` for canonical file comparison.

**Integration role**
Acts as a CLI contract/regression test in the `shadow` usertools `usermod` suite: argument exclusivity, diagnostics, and transactional safety on invalid invocation.

**Risks**
- Usage text diff is sensitive to harmless wording/format changes across versions/locales.
- Hardcoded exit code `2` may fail if upstream changes error code conventions.
- Assumes test environment permissions allow calling `usermod` and touching `/etc` via harness redirection/setup.

**Study notes**
The test verifies three layers: failure occurrence, failure semantics (code/message), and zero side effects. This is a good pattern for other invalid-argument cases.

