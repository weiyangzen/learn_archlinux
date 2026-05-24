# Research: sources/desktop/flatpak/tests/try-syscall.c

Source group: `group-009722-1ced7f63419e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/tests/testlibrary.c`

**Purpose**
- End-to-end and API-level regression suite for Flatpak’s C library (`libflatpak`) using GLib test framework.
- Validates installations, remotes, refs, transactions, bundles, related refs, update semantics, instance lifecycle, override handling, and multi-installation behavior.

**Important symbols/configuration**
- Global test environment state: `testdir`, `flatpak_*dir`, `gpg_homedir`, `gpg_args`, `repo_collection_id`, `httpd_port`, `httpd_pid`.
- Core setup/teardown:
  - `global_setup()`: creates isolated XDG/Flatpak dirs, sets env vars, starts DBus test bus, copies GPG keys, builds test repos/bundle, launches HTTP server, adds remotes.
  - `global_teardown()`: stops DBus/server, kills gpg-agent, removes temp tree.
- Command wrapper: `run_test_subprocess()` (spawn, capture logs, enforce exit status).
- Repository/content mutators: `make_test_runtime()`, `make_test_app()`, `update_test_app*()`, `update_test_runtime()`, `update_repo()`, `rename_test_app()`.
- Cleanup utility: `empty_installation()` (uninstall all refs, run triggers, prune, drop caches).
- Main test registration in `main()` maps many `/library/*` test cases.

**Dependencies**
- GLib/GIO/GObject test primitives and memory helpers (`g_autoptr`, `g_assert_*`, `GTestDBus`, `GFileMonitor`).
- Flatpak public API types (`FlatpakInstallation`, `FlatpakTransaction`, `FlatpakRemote`, `FlatpakRef`, etc.).
- OSTree (`OstreeRepo`) for remote config verification not exposed by Flatpak API.
- Local helper scripts/binaries in test dist (`make-test-*.sh`, web server launcher, keyring files).

**Integration role**
- Acts as a high-coverage integration harness between Flatpak API, CLI behavior (via subprocess calls), OSTree metadata, and runtime sandbox/launch behavior.
- Ensures compatibility rules (collection ID + GPG, nodeps/noenumerate semantics, related refs resolution, multi-remote origin correctness) stay stable across refactors.

**Risks / fragility**
- Heavy reliance on external process behavior (`flatpak` CLI, shell scripts, HTTP server, bubblewrap/FUSE availability) can cause environment-dependent failures.
- Global mutable state and ordering assumptions increase coupling between tests.
- Timing-sensitive loops (`sleep`, timeout polling, file monitor events) can be flaky on slow CI.
- Uses deprecated API paths in places (`G_GNUC_BEGIN_IGNORE_DEPRECATIONS`), which may mask migration pressure.

**Study notes**
- Start from `global_setup()` + `setup_repo()` to understand test fixture topology.
- Then trace clusters:
  1. remote/ref parsing and metadata
  2. transaction add/run signals and side effects
  3. update/related-ref/language-subpath logic
  4. flatpakref/bundle install paths
- `empty_installation()` is central to test isolation; many test expectations depend on it being correct.

---

## `sources/desktop/flatpak/tests/try-syscall.c`

**Purpose**
- Tiny syscall probe utility for seccomp regression tests (shared by Flatpak and Bubblewrap).
- Executes named syscalls with intentionally invalid args and returns the last `errno`, enabling policy assertions in higher-level tests.

**Important symbols/configuration**
- ABI-specific syscall base handling: `MISSING_SYSCALL_BASE` for MIPS/ia64/alpha/x32.
- Fallback syscall number define: `__NR_clone3` if absent in headers.
- Fault-injection constants:
  - `WRONG_POINTER` (`(char*)1`) to trigger `EFAULT`.
  - invalid fd `-1` to trigger `EBADF`.
- CLI verbs handled in `main()`: `chmod`, `chroot`, `clone3`, several `ioctl` variants, `listen`, `prctl`, plus `print-errno-values`.

**Dependencies**
- POSIX/Linux syscall headers (`syscall`, `ioctl`, `prctl`, socket/stat types).
- No Flatpak API dependency; intended as a generic low-level helper binary.

**Integration role**
- Provides deterministic “blocked vs not blocked” signal for sandbox/seccomp tests without destructive side effects.
- Lets parent tests compare observed `errno` (e.g., `EPERM`/`ENOSYS` vs `EFAULT`/`EBADF`) to expected policy behavior.

**Risks / fragility**
- Kernel and architecture differences may alter exact errno behavior for edge syscalls.
- String-based command interface is strict; unsupported tokens return `ENOENT`.
- Keep-in-sync requirement with Bubblewrap copy is manual and easy to drift.

**Study notes**
- Key design pattern: intentionally invalid arguments to avoid real state changes.
- Review LP64-only CVE path (`"ioctl TIOCSTI CVE-2019-10063"`) for compatibility/security regression coverage.

---

## `sources/desktop/flatpak/tests/web-server.py`

**Purpose**
- Lightweight local HTTP server for Flatpak tests, serving repository content and simulating auth/header behaviors.

**Important symbols/configuration**
- `RequestHandler.handle_tokens()`:
  - If `<requested-path>.need_token` exists, requires `Authorization: Bearer <token>`.
  - Returns `401` for missing/wrong token.
- `RequestHandler.log_flatpak_headers()`:
  - Appends selected request headers (`Flatpak-Ref`, `Flatpak-Upgrade-From`, `Flatpak-Is-Update`) to optional log file.
- `do_GET()`:
  - logs headers, enforces token gate, deletes `If-Modified-Since`, then delegates to `SimpleHTTPRequestHandler`.
- `run(dir, headers_log)`:
  - binds `127.0.0.1` on ephemeral port, writes `httpd-port` and `httpd-pid`, optionally signals fd `3`, serves forever.

**Dependencies**
- Python stdlib only (`http.server`, `HTTPStatus`, `os`, etc.).
- Consumed by Flatpak test harness/scripts expecting `httpd-port`/`httpd-pid` side files.

**Integration role**
- Provides deterministic local remote endpoint for Flatpak fetch/update tests.
- Supports test scenarios for bearer-token gating and header emission verification.
- Integrates with C test harness via filesystem coordination (`httpd-port`, `httpd-pid`) rather than RPC.

**Risks / fragility**
- Directly mutating headers via `self.headers.__delitem__` is implementation-coupled.
- Broad `except` around fd `3` readiness signal hides startup issues.
- Unused imports indicate script drift and potential maintenance debt.
- Single-threaded simple server may bottleneck if test concurrency increases.

**Study notes**
- Focus on `.need_token` convention and header logging side-effects; those are the test-specific behaviors beyond stock `SimpleHTTPRequestHandler`.
- Verify how `test-webserver.sh` launches this script (fd `3` readiness path matters for synchronization).

