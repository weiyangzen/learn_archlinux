# Research: sources/desktop/flatpak/tests/test-update-remote-configuration.sh

Source group: `group-009721-b74d21afe822`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/flatpak/tests/test-run.sh`
- **Purpose:** End-to-end integration test for `flatpak run/install/update` behavior, covering app deployment layout, exports, sandbox env, namespace sharing, overrides, subpaths, version gates, permission hardening, and `--persist`.
- **Important symbols/config:** `setup_repo/install_repo`, `run/run_sh`, `ARGS`, `U`, `ARCH`, `FL_DIR`, `TEST_DATA_DIR`, `USE_SYSTEMDIR`, plus many `assert_*` helpers from `libtest.sh`.
- **Dependencies:** bubblewrap (`skip_without_bwrap`), revokefs/fuse, ostree CLI, host tools (`update-desktop-database`, `update-mime-database`, `gtk-update-icon-cache`), test repo builders (`make_updated_app`, `update_repo`).
- **Integration role:** Acts as a broad regression suite for core runtime/install/update semantics and multiple CVE protections (notably command parsing and persist symlink escape).
- **Risks:** Very broad script with environment-sensitive branches; timing/state coupling and host-specific paths (`/etc` vs `/usr/lib/os-release`) can cause flaky behavior.
- **Study notes:** Good map of Flatpak contract surface; especially useful for understanding expected XDG remapping, host bind behavior, and update refusal rules (downgrades, version requirements).

### `sources/desktop/flatpak/tests/test-seccomp.sh`
- **Purpose:** Verifies syscall filtering policy in sandboxed app execution.
- **Important symbols/config:** `try_syscall()` wrapper runs helper binary via `flatpak run`; loops over `extra_argv` including `--allow=multiarch`; checks errno constants from helper output.
- **Dependencies:** `try-syscall` test binary, bubblewrap, libtest harness, errno mapping from helper (`print-errno-values`).
- **Integration role:** Security regression coverage for blocked syscalls/ioctls tied to historical CVEs (clone3, TIOCSTI variants, TIOCLINUX).
- **Risks:** Kernel/arch behavior can blur blocked-vs-not-implemented (`ENOSYS`) and includes architecture skip branch (`ENOENT` on 32-bit replication case).
- **Study notes:** Uses errno-based oracle design: benign calls expected to fail naturally (`EBADF`/`EFAULT`), harmful calls expected policy-denied (`EPERM`/`ENOSYS`).

### `sources/desktop/flatpak/tests/test-sideload.sh`
- **Purpose:** Tests sideload repository flows (`create-usb`, implicit/explicit sideload, offline installs/updates, non-downgrade behavior).
- **Important symbols/config:** `USE_COLLECTIONS_IN_SERVER/CLIENT=yes`, sideload links under `$FL_DIR/sideload-repos` and `$FLATPAK_RUN_DIR/sideload-repos`, commit comparisons (`OLD_COMMIT`, `NEW_COMMIT`).
- **Dependencies:** libtest repo/httpd setup, ostree tooling, collection IDs/mirror refs support.
- **Integration role:** Validates that client can source objects from local sideload repos while preserving remote semantics and upgrade safety.
- **Risks:** Heavy filesystem and repo mutation (`mv repos/test/objects`) plus symlink-based sideload activation can be brittle if cleanup is interrupted.
- **Study notes:** Strong coverage of mixed online/offline behavior and object fetch minimization (asserting shared object not fetched over HTTP).

### `sources/desktop/flatpak/tests/test-subset.sh`
- **Purpose:** Verifies repo subset metadata generation and client-side subset filtering.
- **Important symbols/config:** `EXPORT_ARGS="--subset=..."`, `flatpak repo --branches --subset`, `remote-modify --subset=...`.
- **Dependencies:** build/export helpers (`make-test-app.sh`), GPG args, appstream update path checks.
- **Integration role:** Ensures subset-aware remotes only expose/install/update intended refs and appstream entries.
- **Risks:** Subset correctness depends on export/update ordering; small assertion typo risk exists (`remote-subset1.txt` checked during subset2 phase).
- **Study notes:** Demonstrates subset model: shared baseline refs (Hello/Platform) plus subset-specific apps, and runtime switchability of remote subset config.

### `sources/desktop/flatpak/tests/test-summaries.sh`
- **Purpose:** Validates subsummary generation, history/delta integrity, and client cache update behavior across arches.
- **Important symbols/config:** helper funcs `active_subsets`, `verify_subsummaries`, summary digest verification via `gunzip_sha256`, cache path `$FL_CACHE_DIR/summaries`.
- **Dependencies:** flatpak repo tooling, ostree commit cloning (`build-commit-from`), local HTTP log inspection.
- **Integration role:** Regression suite for summary scaling mechanisms (subset hashes + deltas) and selective per-arch cache refresh.
- **Risks:** Time-sensitive file mtime logic (`sleep 1`) and many generated refs may increase runtime/flakiness.
- **Study notes:** Key invariant: number of `.delta` files equals subset history count; old summary files retained as historical chain.

### `sources/desktop/flatpak/tests/test-unused.sh`
- **Purpose:** Complex scenario generator for validating `list-unused` and `--filter-autoprune` dependency analysis.
- **Important symbols/config:** many builders (`make_runtime`, `make_app`, extension wiring), placement map `installs_in`, pinning maps, `finish_args`, `FLATPAK_GL_DRIVERS=ACTIVEGL`.
- **Dependencies:** `list-unused` helper binary in builddir, dual user/system installs (`USE_SYSTEMDIR=yes`), test repo creation/update.
- **Integration role:** Exercises dependency graph rules (direct use, sdk/runtime deps, extensions, pinning, shadowing between user/system installs, exclusion semantics).
- **Risks:** Large mutable state in bash associative arrays; subtle typo risk (`app_add_autoprune_extension` writes via `$RUNTIME` key).
- **Study notes:** Excellent reference for Flatpak “used vs unused” semantics; especially important for cross-installation shadowing behavior.

### `sources/desktop/flatpak/tests/test-update-portal.c`
- **Purpose:** D-Bus test client for Flatpak portal update-monitor API, including monitor notifications and progress-state validation.
- **Important symbols/config:** `create_monitor()`, `PortalFlatpakUpdateMonitor`, `progress_cb()`, `UpdateStatus` enum, `update_*_test` variants, parent/child pipe handshake in `main`.
- **Dependencies:** GLib/GIO D-Bus, generated portal client headers (`flatpak-portal.h`, `flatpak-portal-dbus.h`), session bus availability.
- **Integration role:** Provides programmable assertions for portal-side update behavior used by shell test harness.
- **Risks:** Child process enters infinite main loop for monitor mode; relies on external kill/cleanup. Progress assumptions (`expected_n_ops=2`) couple to current updater behavior.
- **Study notes:** Clean separation between setup failure reporting (status pipe) and async progress validation in GLib main loop.

### `sources/desktop/flatpak/tests/test-update-portal.sh`
- **Purpose:** Black-box test of portal update monitor/update operations using `test-update-portal` binary.
- **Important symbols/config:** `run_with_sandboxed_bus`, polling loops for `update_available`, commit tracking vars, mask/unmask behavior, `BUILD_FINISH_ARGS` permission-delta tests.
- **Dependencies:** repo mutation helpers (`make_updated_app`), sandboxed D-Bus harness, compiled `test-update-portal`.
- **Integration role:** Verifies end-user portal update flow: detection, update success/null/failure, masked refs, and permission-change NotSupported path.
- **Risks:** Polling-time assumptions (15s windows) and forced `kill -9` monitor termination can hide teardown bugs.
- **Study notes:** Captures portal policy: certain permission changes block in-place update via portal and must surface `NotSupported`.

### `sources/desktop/flatpak/tests/test-update-remote-configuration.sh`
- **Purpose:** Tests client migration of remote config fields, mainly `collection-id` deployment semantics and security constraints.
- **Important symbols/config:** `UPDATE_REPO_ARGS` combinations (`--deploy-collection-id`, `--deploy-sideload-collection-id`), explicit config assertions in `${FL_DIR}/repo/config`.
- **Dependencies:** repo setup/update helpers, ostree summary metadata rewrite, signed repo config.
- **Integration role:** Ensures config updates are adopted only when server explicitly deploys them and rejects malicious collection-id replacement.
- **Risks:** Direct server config edits and summary metadata manipulation are fragile if update pipeline changes.
- **Study notes:** Important security invariant: client should not auto-switch to a different non-empty collection ID from server metadata.

### `sources/desktop/flatpak/tests/test-upgrade-from-header.sh`
- **Purpose:** Verifies HTTP request headers for installs/updates, especially `Flatpak-Upgrade-From` commit provenance.
- **Important symbols/config:** local `httpd()` override enabling header log capture, `httpd-headers-log`, `APP_REF`, remote tracking ref deletion scenario.
- **Dependencies:** `web-server.py` with header logging support, repo update helpers, libtest HTTP harness.
- **Integration role:** Ensures client sends metadata enabling smarter server-side behaviors/analytics and handles missing local remote-tracking refs.
- **Risks:** Custom server wrapper behavior must stay in sync with `web-server.py` arg contract.
- **Study notes:** Good edge-case coverage: upgrade header still derived when local `refs/remotes/...` file is absent.

### `sources/desktop/flatpak/tests/test-webserver.sh`
- **Purpose:** Minimal launcher to start `web-server.py` against a directory and wait for readiness.
- **Important symbols/config:** FIFO `httpd-pipe` readiness handshake, positional `dir` arg.
- **Dependencies:** Python web server helper script in same directory.
- **Integration role:** Utility script reused by tests needing deterministic HTTP startup.
- **Risks:** No cleanup/trap logic; assumes caller handles process lifecycle.
- **Study notes:** Simple but central synchronization primitive for networked tests.

### `sources/desktop/flatpak/tests/test-wrapper.sh`
- **Purpose:** Feature wrapper that maps filename-encoded test variants (`@system,deltas.wrap`) to environment flags, then sources base `.sh`.
- **Important symbols/config:** case mapping to `USE_SYSTEMDIR`, `USE_DELTAS`, `SUMMARY_FORMAT`, OCI flags, HTTPS flag.
- **Dependencies:** naming convention of wrapped files, downstream scripts reading these env vars.
- **Integration role:** Enables matrix-style test variants without duplicating scripts.
- **Risks:** Unknown feature hard-fails; parsing relies on filename format correctness.
- **Study notes:** Useful entry point for understanding test parameterization strategy.

### `sources/desktop/flatpak/tests/test.filter`
- **Purpose:** Filter policy fixture for tests.
- **Important symbols/config:** `deny *` then `allow org.test.Platform`.
- **Dependencies:** parser/evaluator tested in Flatpak filter logic.
- **Integration role:** Minimal allowlist example used to validate deny-by-default behavior.
- **Risks:** Extremely strict filter can unintentionally block dependent refs in broader scenarios.
- **Study notes:** Encodes precedence expectation: specific allow overrides global deny.

### `sources/desktop/flatpak/tests/test.portal.in`
- **Purpose:** Portal descriptor fixture for test desktop portal implementation registration.
- **Important symbols/config:** `DBusName=org.freedesktop.impl.portal.desktop.test`, `Interfaces=...Access`, `UseIn=test`.
- **Dependencies:** Portal discovery machinery consuming `.portal` files.
- **Integration role:** Provides isolated test portal identity/visibility.
- **Risks:** Limited interface list; tests depending on other portal interfaces must use other fixtures.
- **Study notes:** Declarative config, no logic; mainly for environment wiring.

### `sources/desktop/flatpak/tests/testapp.c`
- **Purpose:** Unit tests for app-facing CLI utilities and formatting/parsing helpers.
- **Important symbols/config:** tests for prompts, choice formatting, column selection, ellipsizing, table printer layout, number parsing, branch detection, datetime parser.
- **Dependencies:** internal Flatpak private headers (`flatpak-builtins-utils.h`, table printer, parse-datetime), GLib test framework.
- **Integration role:** Guards user-visible CLI behavior and output formatting invariants.
- **Risks:** String-literal exact-match assertions are sensitive to formatting refactors and locale/TTY assumptions.
- **Study notes:** Captures expected non-interactive prompt behavior (auto “n”/“0”) and Unicode-aware ellipsization semantics.

### `sources/desktop/flatpak/tests/testcommon.c`
- **Purpose:** Broad unit-test suite for shared core utilities (refs, filters, parsing, quoting, X11 display parsing, path/string safety).
- **Important symbols/config:** `test_decompose`, `test_filter`, `test_parse_appdata`, `test_envp_cmp`, `test_string_escape`, `test_validate_path_characters`; several CVE-tagged tests.
- **Dependencies:** Flatpak internal/private APIs, GLib regex/shell/date helpers, architecture-specific conditionals.
- **Integration role:** Core correctness/security regression net for shared library behaviors used across CLI/runtime paths.
- **Risks:** High coupling to internal API contracts; many strict assertions may require synchronized updates with implementation changes.
- **Study notes:** Particularly valuable for security-sensitive text/path handling and ref parsing invariants.

### `sources/desktop/flatpak/tests/testlib.c`
- **Purpose:** Test support library for isolated filesystem/env setup, temporary D-Bus daemon lifecycle, stdout/stderr redirection helpers.
- **Important symbols/config:** `isolated_test_dir_global_setup/teardown`, `tests_dbus_daemon_setup/teardown`, `replace_tokens()`, `tests_stdout_to_stderr_begin/end`.
- **Dependencies:** GLib/GIO subprocess APIs, `libglnx` recursive delete, external `dbus-daemon`, `session.conf.in` token substitution.
- **Integration role:** Common infrastructure enabling deterministic, isolated test execution across C tests.
- **Risks:** Hard dependency on `dbus-daemon` binary and temporary dir cleanup; alarm-based address read can fail under heavy load.
- **Study notes:** Environment shaping mirrors shell tests (`HOME`, XDG dirs, runtime dir), making cross-language test expectations consistent.

### `sources/desktop/flatpak/tests/testlib.h`
- **Purpose:** Public header for `testlib.c` helpers and assertion convenience macros.
- **Important symbols/config:** `TestsDBusDaemon` struct, stdout-to-stderr scoped helper macro, `assert_cmpstr_free_{lhs,rhs,both}` macros.
- **Dependencies:** GLib/GIO/libglnx types and autoptr cleanup support.
- **Integration role:** Shared utility API for C test binaries in this suite.
- **Risks:** Macro misuse can obscure side effects if expressions are not pure.
- **Study notes:** Macros reduce memory-leak boilerplate in assertion-heavy tests and standardize cleanup patterns.

