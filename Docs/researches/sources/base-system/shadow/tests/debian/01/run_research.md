# Research: sources/base-system/shadow/tests/debian/01/run

Source group: `group-005169-e8a6f7b6f56c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/debian/01/run`

### Purpose
This shell test validates Debian package file manifests for `login` and `passwd` by comparing currently installed file lists against expected snapshots (`data/login_files`, `data/passwd_files`). It acts as a packaging regression check (debdiff-style).

### Important symbols / configuration
- `set -e`: aborts on first failing command, so any `diff` mismatch fails the test.
- `cd $(dirname $0)`: ensures relative paths resolve from the test directory.
- `save()`: creates `tmp/` if missing.
- `restore()`: deletes generated temp files and removes `tmp/`.
- `trap 'restore' 0`: guarantees cleanup on script exit.
- `dpkg -L login | sort > tmp/login_files`
- `dpkg -L passwd | sort > tmp/passwd_files`
- `diff -u data/* tmp/*`: unified diff against expected baselines.

### Dependencies
- Debian tooling/package database: `dpkg`
- Core utilities: `sort`, `diff`, `rm`, `rmdir`, `mkdir`
- Installed packages: `login`, `passwd`
- Baseline files under `data/`

### Integration role
Part of `shadow` Debian test suite; checks that package contents remain exactly as expected after build/install, catching unintended file additions/removals/relocations in distribution packaging.

### Risks / fragility
- Assumes `login` and `passwd` are installed in test environment.
- Strict exact-file-list comparison can fail on legitimate distro/version packaging changes.
- Cleanup expects `tmp/login_files` and `tmp/passwd_files` to exist; with `set -e`, early failures before file creation could make `restore()` fail unless files are present.
- Uses unquoted `$(dirname $0)` (low risk here, but path spaces could break).

### Study notes
- This is a pure packaging conformance test, not functional auth behavior testing.
- Baseline maintenance (`data/login_files`, `data/passwd_files`) is central: any packaging update should intentionally refresh these fixtures.
- The `sort` step normalizes `dpkg -L` ordering, reducing false diffs from output order changes.

