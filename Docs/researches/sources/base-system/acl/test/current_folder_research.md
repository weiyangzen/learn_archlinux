# Folder Research: sources/base-system/acl/test

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 20
- Recursive files: 26
- Direct child folders: 2

## Direct Child Folders

- `sources/base-system/acl/test/nfs`
- `sources/base-system/acl/test/root`

## Direct File Signals

### `sources/base-system/acl/test/.gitignore`

- Status: `OK`
- Ignores per-test temporary working directories created by the test harness (`*.dir/`), preventing noisy status changes after test runs.
- - Pattern: `*.dir/`

### `sources/base-system/acl/test/Makemodule.am`

- Status: `OK`
- Automake fragment defining ACL test inventory, expected-failure tests, extra distributed test assets, and a preloadable lookup shim library used during tests.
- - `XFAIL_TESTS`: includes NFS-related tests expected to fail in some environments.

### `sources/base-system/acl/test/cp.test`

- Status: `OK`
- Verifies `cp` ACL-preservation behavior: ACLs should not copy by default, but should copy when preservation flags (`-p`, `-rp`) are used.
- - Uses `umask 022` baseline.

### `sources/base-system/acl/test/getfacl-lfs.test`

- Status: `OK`
- Smoke test for `getfacl` large-file handling by creating a sparse large file and ensuring ACL retrieval does not fail.
- - Sparse file creation: `dd bs=65536 seek=32768 if=/dev/null of=large-file`.

### `sources/base-system/acl/test/getfacl-noacl.test`

- Status: `OK`
- Validates `getfacl` option parsing and traversal behavior on systems with or without ACL support.
- - Exercises flags: `--omit-header`, `--access`, `-d`, `--skip-base`, `--all-effective`, `--no-effective`, `-dR`, `-dLR`.

### `sources/base-system/acl/test/getfacl-recursive.test`

- Status: `OK`
- Checks recursive path handling of `getfacl` under symlink topologies, comparing physical (`-P`), default, and logical (`-L`) traversal modes.
- - Constructs nested tree with symlink from `1/2/link` to `1/link`.

### `sources/base-system/acl/test/make-tree`

- Status: `OK`
- Utility shell script for generating a multi-level directory/file tree, likely for stress/performance or manual ACL experiments.
- - Parameters with defaults: `LEVELS=3`, `DIRS=10`, `FILES=10`, `NUMBER_OF_ACLS=50`.

### `sources/base-system/acl/test/malformed-restore-double-owner.acl`

- Status: `OK`
- Negative-test fixture for `setfacl --restore`, intentionally malformed by including duplicate `# owner:` metadata lines.
- - Duplicate headers:

### `sources/base-system/acl/test/malformed-restore.test`

- Status: `OK`
- Regression tests malformed `setfacl --restore` inputs, including known bug reference path, and validates rejection with `Invalid argument`.
- - Uses fixture copy: `%TESTDIR/malformed-restore-double-owner.acl`.

### `sources/base-system/acl/test/misc.test`

- Status: `OK`
- Large end-to-end ACL behavior suite covering base ACLs, named users/groups, default ACL inheritance, mask semantics, chmod interplay, symlink/dangling link handling, escaped identity names, and malformed restore input.
- - Requires ACL filesystem and test identities (`bin`, `daemon`, group `daemon`, plus `users`).

### `sources/base-system/acl/test/run`

- Status: `OK`
- Custom Perl test harness that parses `.test` scripts, executes command blocks, compares expected output lines (literal or regex), reports pass/fail, and isolates each test in a temporary directory.
- - CLI options: `-l` (run up to line), `-v` (verbose), `-t` (parsed but unused in shown logic).

### `sources/base-system/acl/test/runwrapper`

- Status: `OK`
- Wrapper script around `test/run` that conditionally preloads the test lookup shared library so passwd/group resolution uses fixture-backed overrides.
- - Checks `.libs/libtestlookup.so` in current working directory.

### `sources/base-system/acl/test/sbits-restore.test`

- Status: `OK`
- Validates that `setfacl --restore` reapplies special permission bits (SUID, SGID, sticky) along with ACL metadata.
- - Sets special bits using `chmod u+s`, `chmod g+s`, and `chmod +t`.

### `sources/base-system/acl/test/setfacl-X.test`

- Status: `OK`
- Tests `setfacl` `X` permission behavior (execute only for directories/already-executable files) across mixed file/dir targets and varying argument orders.
- - Establishes default ACL on cwd: `setfacl -dm u:bin:rwx .`.

### `sources/base-system/acl/test/sort-getfacl-output`

- Status: `OK`
- Small Perl helper that normalizes `getfacl` recursive output ordering by sorting ACL record blocks separated by blank lines.
- - `undef $/;` reads entire stdin as one string.

### `sources/base-system/acl/test/test.group`

- Status: `OK`
- Fixture group database used by preload override library to provide deterministic `getgr*` lookup behavior in tests.
- - Entries include `root`, `bin`, `daemon`, `users`, and a very long group name (`looooooooo...group`).

### `sources/base-system/acl/test/test.passwd`

- Status: `OK`
- Fixture passwd database for deterministic `getpw*` lookup behavior during tests via preloaded shim.
- - Includes users: `root`, `bin`, `daemon`, plus escaped-backslash names `domain\user` and `domain\12345`.

### `sources/base-system/acl/test/test_group.c`

- Status: `OK`
- Implements exported `getgrnam(_r)` and `getgrgid(_r)` replacements that read `test/test.group`, intended for LD_PRELOAD-based deterministic group lookup during tests.
- - Fixture path constant: `BASEDIR "/test/test.group"`.

### `sources/base-system/acl/test/test_passwd.c`

- Status: `OK`
- Provides exported `getpwnam(_r)` and `getpwuid(_r)` overrides backed by `test/test.passwd`, used via LD_PRELOAD to stabilize passwd lookups in tests.
- - Fixture path constant: `BASEDIR "/test/test.passwd"`.

### `sources/base-system/acl/test/utf8-filenames.test`

- Status: `OK`
- Regression test for `setfacl --restore` handling of very long UTF-8 path components and multibyte filenames.
- - Defines long UTF-8 variable `UPATH` (~250-byte component) and nests it across multiple path levels.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
