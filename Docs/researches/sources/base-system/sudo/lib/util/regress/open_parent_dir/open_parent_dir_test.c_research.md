# Research: sources/base-system/sudo/lib/util/regress/open_parent_dir/open_parent_dir_test.c

Source group: `group-008292-b9f7534eb5d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/lib/util/regress/open_parent_dir/open_parent_dir_test.c`

**Purpose**
- Regression-style C test for `sudo_open_parent_dir()`: verifies parent-directory creation/opening behavior for nested paths and checks that the target leaf path itself is not created.
- Exercises three scenarios: new deep path, existing final component, and missing final component.

**Important symbols / configuration**
- `run_test(const char *tdir, const char *path, uid_t uid, gid_t gid)`: core helper that builds `tdir/path`, calls `sudo_open_parent_dir(...)`, and validates filesystem state with `stat()`/`fstat()`.
- `sudo_open_parent_dir(fullpath, uid, gid, 0700, false)`: key API under test (owner/group + mode + final boolean flag).
- Globals: `static int errors = 0, ntests = 0;` track test accounting.
- `SUDO_ERROR_WRAP 0`: disables error-wrapping behavior from sudo utility headers for this test build.
- `main()`: parses `-v` (ignored), sets up temp dir via `mkdtemp`, runs tests, cleanup via `system("rm -rf ...")`, prints success rate, returns error count.

**Dependencies**
- POSIX/syscall layer: `mkdtemp`, `snprintf`, `stat`, `fstat`, `openat`, `unlinkat`, `close`, `system`, `geteuid/getegid`.
- Sudo utility libs: `<sudo_compat.h>`, `<sudo_fatal.h>`, `<sudo_util.h>` for helpers/logging and `sudo_open_parent_dir`.
- Build-time config: `<config.h>` and `PATH_MAX`, `ssizeof(...)` macro usage.

**Integration role**
- Lives under `lib/util/regress`, so it is a low-level utility regression test rather than policy/plugin logic.
- Validates contract details important to callers of `sudo_open_parent_dir`: returned fd should reference parent dir inode/device, and only parent path should be materialized.

**Risks / notable issues**
- `run_test()` appears to always return `-1` (`ret` initialized to `-1`, never updated), and it closes `dfd` before return. In `main()`, follow-up checks guarded by `if (dfd != -1)` therefore never execute. This looks like a functional defect in the test code path.
- Cleanup uses `system("rm -rf ...")`; path is quoted but still shell-based and less robust than direct recursive unlink logic.
- Test output can look “successful” while skipping intended post-checks due to the `run_test` return-value behavior above.

**Study notes**
- Focus first on expected semantics of `sudo_open_parent_dir`: creation boundary (parent only), ownership/mode application, and fd identity guarantees.
- If auditing/fixing, inspect nearby regress tests for intended helper pattern (`return dfd` vs close internally), then reconcile `main()`’s `openat`/`unlinkat` usage with helper lifecycle.
- Useful quick check: compile with warnings/static analysis; this function should surface suspicious control/data-flow around `ret` and `dfd`.

