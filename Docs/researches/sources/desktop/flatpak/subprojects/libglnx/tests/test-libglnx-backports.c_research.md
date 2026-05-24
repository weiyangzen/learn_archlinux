# Research: sources/desktop/flatpak/subprojects/libglnx/tests/test-libglnx-backports.c

Source group: `group-009715-8743391353a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/subprojects/libglnx/tests/libglnx-testlib.c`
- **Purpose:** Provides test-only RAII helpers to run tests inside an isolated temporary directory and restore process CWD afterwards.
- **Important symbols/config:** `_GLnxTestAutoTempDir` stores previous CWD path, previous CWD fd, and `GLnxTmpDir`; `_glnx_test_auto_temp_dir_enter()` creates temp dir + `fchdir`; `_glnx_test_auto_temp_dir_leave()` restores CWD and deletes temp dir.
- **Dependencies:** GLib alloc/error/assert APIs, `glnx_mkdtemp`, `glnx_opendirat`, `glnx_tmpdir_delete`, `glnx_close_fd`, POSIX `fchdir`.
- **Integration role:** Used by tests via header macros/autoptr cleanup to make filesystem-mutating tests hermetic.
- **Risks:** Uses `g_error()`/assert-heavy failure model (hard abort on setup/teardown failure); CWD is process-global so parallel tests in one process would be unsafe.
- **Study notes:** This file is foundational for deterministic test environment setup in `fdio`, `chase`, and `shutil` tests.

## `sources/desktop/flatpak/subprojects/libglnx/tests/libglnx-testlib.h`
- **Purpose:** Declares test helper types/macros for scoped error handling and scoped temporary directories.
- **Important symbols/config:** `_GLnxTestAutoError` cleanup asserts no error; `_GLNX_TEST_DECLARE_ERROR(local_error, error)` standardizes local `GError**`; `_GLNX_TEST_SCOPED_TEMP_DIR` creates auto-cleaned temp-dir guard.
- **Dependencies:** GLib `g_autoptr` support and `glnx-backport-autoptr.h`.
- **Integration role:** Shared header included by multiple tests to enforce consistent error/assert style and cleanup semantics.
- **Risks:** Cleanup-time `g_assert_no_error()` means latent errors abort at scope end, which can hide exact failure location if not cleared deliberately.
- **Study notes:** Pattern encourages “return on failure” with automatic assertion of clean error state.

## `sources/desktop/flatpak/subprojects/libglnx/tests/meson.build`
- **Purpose:** Defines build graph for test support library, test helper executable, and per-feature test binaries.
- **Important symbols/config:** `libglnx_testlib` static library; `libglnx_testlib_dep` dependency wrapper; conditional `if get_option('tests')`; list-driven loop for test executables.
- **Dependencies:** `libglnx_dep`, `libglnx_deps`; test binaries additionally link `libglnx_testlib_dep`.
- **Integration role:** Central wiring point that ensures consistent linkage and that `testing-helper` is built and available as dependency for `test-libglnx-testing`.
- **Risks:** Test set is manually enumerated; missing new test source from `test_names` silently omits it from CI runs.
- **Study notes:** `depends: testing_helper` ensures helper exists before tests that spawn it.

## `sources/desktop/flatpak/subprojects/libglnx/tests/test-libglnx-backports.c`
- **Purpose:** Validates backported/compat utility behavior (`g_closefrom`, `g_fdwalk_set_cloexec`, `g_memdup2`, `g_steal_fd`, `g_strv_equal`).
- **Important symbols/config:** `test_closefrom()` checks fd states before/after CLOEXEC+closefrom using fork child; subprocess path for EINVAL checks; tests version-gated with `GLIB_CHECK_VERSION`.
- **Dependencies:** GLib test framework, glib-unix helpers, POSIX fd/syscall APIs (`fcntl`, `fork`, `waitpid`, `close`).
- **Integration role:** Regression coverage for libglnx compatibility shims across older GLib behavior differences.
- **Risks:** Depends on Unix process/fd semantics and test environment stability; undefined-behavior branch (`g_test_undefined`) may not run in normal configurations.
- **Study notes:** Child exit status encodes failing FD (`100 + fd`), making diagnosis straightforward.

## `sources/desktop/flatpak/subprojects/libglnx/tests/test-libglnx-chase.c`
- **Purpose:** Exhaustively tests path resolution/chasing APIs (`glnx_chaseat`, `glnx_chase_and_statxat`) under relative/absolute paths, symlinks, and resolve flags.
- **Important symbols/config:** Debug flags `GLNX_CHASE_DEBUG_NO_OPENAT2`/`NO_OPEN_TREE` force fallback paths; helpers `check_chase*` and `check_chase_and_statxat*` validate all implementations; heavy use of `GLNX_CHASE_*` flags.
- **Dependencies:** libglnx chase/shutil/statx APIs, GLib test/error APIs, POSIX `openat/symlinkat/fstatat`.
- **Integration role:** Confirms semantic consistency across kernel feature paths (`openat2`, `open_tree`, classic `openat`) and security-sensitive resolution modes.
- **Risks:** Linux-specific assumptions (`/proc/self/fd`, `statx`, O_PATH semantics); assertions compare specific `G_IO_ERROR` codes that may vary if implementation changes.
- **Study notes:** Good map of intended security contract for `RESOLVE_BENEATH`, `RESOLVE_IN_ROOT`, and `RESOLVE_NO_SYMLINKS`.

## `sources/desktop/flatpak/subprojects/libglnx/tests/test-libglnx-errors.c`
- **Purpose:** Tests error-construction and prefixing helpers, including errno conversion and auto-prefix scope macros.
- **Important symbols/config:** Exercises `glnx_throw*`, `glnx_null_throw*`, `glnx_throw_errno_prefix`, legacy wrapper `glnx_set_prefix_error_from_errno`, and `GLNX_AUTO_PREFIX_ERROR`.
- **Dependencies:** libglnx error APIs, GLib `GError`, POSIX `open`.
- **Integration role:** Ensures consistent error domain/code/message formatting used across the libglnx API surface.
- **Risks:** Uses fixed ENOENT path assumption (`/enoent-this-should-not-exist`); could theoretically collide on unusual systems.
- **Study notes:** Recursive auto-prefix test (`foo: bar: oops`) documents expected prefix stacking behavior.

## `sources/desktop/flatpak/subprojects/libglnx/tests/test-libglnx-fdio.c`
- **Purpose:** Covers fd/file I/O helpers: rename variants, tmpfile linking, stdio flush wrapper, stat helpers, file copy behavior, and fd reopen semantics.
- **Important symbols/config:** `renameat_test_setup()`, `test_filecopy_procfs()` for pseudo-files, extensive `test_fd_reopen()` scenarios (O_PATH reopen, symlink behavior, CLOEXEC, read-offset reset).
- **Dependencies:** libglnx fdio/shutil/file-copy APIs, GLib test APIs, POSIX fd/path/file syscalls, `err(3)`.
- **Integration role:** Core behavioral regression suite for low-level operations likely consumed by higher layers (e.g., atomic updates, safe copying).
- **Risks:** Some tests are kernel/filesystem dependent (`/proc`, `/sys`, `renameat2`, tmpfile/link capabilities); environment differences can cause skips/failures.
- **Study notes:** Reopen tests implicitly specify a strong contract: preserved target inode, sanitized flags, and predictable error mapping (e.g., symlink + non-O_PATH => ELOOP/G_IO_ERROR_TOO_MANY_LINKS).

## `sources/desktop/flatpak/subprojects/libglnx/tests/test-libglnx-macros.c`
- **Purpose:** Verifies convenience/test macros and iteration helpers.
- **Important symbols/config:** `G_IN_SET` coverage, `GLNX_HASH_TABLE_FOREACH_IT/KV/FOREACH/FOREACH_V` behavior including iterator removal.
- **Dependencies:** GLib hash table/test APIs and macro definitions from libglnx headers.
- **Integration role:** Guards macro correctness and substitution hygiene (metavar naming collision avoidance).
- **Risks:** Assumes deterministic iteration order over small inserted keys in assertions; can be fragile if hash order changes across environments.
- **Study notes:** Contains explicit comment about variable naming to validate macro expansion robustness.

## `sources/desktop/flatpak/subprojects/libglnx/tests/test-libglnx-shutil.c`
- **Purpose:** Negative-path tests for recursive mkdir helper under unsuitable parents and stale directory fd conditions.
- **Important symbols/config:** Uses `_GLNX_TEST_SCOPED_TEMP_DIR`; tests `glnx_shutil_mkdir_p_at` error mapping for file parent (`NOT_DIRECTORY`), broken symlink parent (`NOT_FOUND`), removed base dir (`ENOENT`).
- **Dependencies:** libglnx shutil/fdio helpers, GLib test/error APIs, POSIX `rmdir`, `symlinkat`.
- **Integration role:** Ensures robust error behavior for path-creation helpers under real failure modes.
- **Risks:** Error-code expectations depend on current mapping from `errno` to `G_IO_ERROR`; implementation changes could require test updates.
- **Study notes:** Focuses only on failure semantics, not success-path breadth.

## `sources/desktop/flatpak/subprojects/libglnx/tests/test-libglnx-testing.c`
- **Purpose:** Meta-tests libglnx/GLib testing behavior by spawning `testing-helper` and validating exit-status semantics for assertions/fails/skips/successes.
- **Important symbols/config:** `GTEST_TAP_OR_VERBOSE` version gate; groups for assertion failures, generic failures, skip/incomplete, and success; parses helper stdout/stderr for diagnostic logging.
- **Dependencies:** GLib test/spawn APIs, libglnx `glnx_readlinkat_malloc`, POSIX wait status macros.
- **Integration role:** Validates test harness reliability across GLib versions, especially TAP output and skip/failure status handling.
- **Risks:** Assumes `testing-helper` path resolution via `/proc/self/exe` + sibling binary layout; can break in unusual runner layouts.
- **Study notes:** Explicitly tolerates old GLib behavior where skips may exit `0` instead of `77`.

## `sources/desktop/flatpak/subprojects/libglnx/tests/test-libglnx-xattrs.c`
- **Purpose:** Stress test for concurrent xattr read/write operations to catch race conditions and robustness issues.
- **Important symbols/config:** `XATTR_THREAD_RUN_TIME_USECS` runtime window; mixed reader/writer thread pool; random xattr names/values; iterates directory via `GLnxDirFdIterator`.
- **Dependencies:** libglnx xattr/dirfd helpers, GLib threading/random/time APIs, Linux xattr syscalls (`fsetxattr`).
- **Integration role:** Concurrency-focused reliability test for xattr enumeration/mutation APIs.
- **Risks:** Nondeterministic due to randomness and timing; platform/filesystem xattr support required (skips on `EOPNOTSUPP`).
- **Study notes:** Only mutates `user.test*` attributes to avoid touching security/system labels.

## `sources/desktop/flatpak/subprojects/libglnx/tests/testing-helper.c`
- **Purpose:** Auxiliary executable that exposes controlled pass/fail/skip/assertion-failure test cases for parent tests to spawn.
- **Important symbols/config:** Command-dispatch via `argv1`; special `init-null-argv0` mode; registers many targeted failing assertions (`cmpmem`, `cmpstrv`, `cmpvariant`, etc.); `g_test_disable_crash_reporting`, optional nonfatal assertions by GLib version.
- **Dependencies:** GLib test framework, libglnx headers, locale setup, minimal POSIX I/O/stat.
- **Integration role:** Serves as deterministic child process for `test-libglnx-testing.c` to validate harness-level outcomes and output formatting.
- **Risks:** Relies on strict argv rewriting and command strings; unknown argument hits `g_assert_not_reached` and aborts.
- **Study notes:** Includes Windows stdout binary-mode handling, indicating cross-platform intent even though many surrounding tests are Unix-centric.

