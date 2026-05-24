# Research: sources/desktop/glib/gio/tests/fdo-notification-backend.c

Source group: `group-009791-5c20a285c7ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/gio/tests/error.c`
- **Purpose:** Verifies mapping functions from platform/file errors to `GIOErrorEnum`: `g_io_error_from_errno()`, deprecated `g_io_error_from_file_error()`, and `g_io_error_from_win32_error()`.
- **Important symbols/configuration:** Massive `#ifdef`-guarded errno coverage; `GLIB_DISABLE_DEPRECATION_WARNINGS` enabled for legacy API tests; explicit critical-log expectation for invalid `GFileError` input.
- **Dependencies:** `gio/gio.h`, `<errno.h>`, optional `<winsock2.h>` on Windows, GLib test APIs.
- **Integration role:** Regression safety net for cross-platform error normalization used by higher-level I/O APIs.
- **Risks:** Platform variability can hide gaps (tests only assert codes present at compile-time); Windows mapping path is skipped on non-Windows.
- **Study notes:** Good reference matrix for how GLib collapses many OS-level errors into fewer `G_IO_ERROR_*` classes.

### `sources/desktop/glib/gio/tests/fake-desktop-portal.c`
- **Purpose:** In-process fake `org.freedesktop.portal.Desktop` service for tests (OpenURI/OpenFile flows and request-response object lifecycle).
- **Important symbols/configuration:** `GFakeDesktopPortalThread` (threaded portal host), `handle_request()`, `get_request_path()`, request state capture (`request_activation_token`, `request_uri`), name ownership sync via cond/mutex.
- **Dependencies:** GObject, GDBus skeletons from generated headers (`fake-openuri-portal-generated.h`, `fake-request-portal-generated.h`), `GUnixFDList`, thread-default `GMainContext`.
- **Integration role:** Lets tests run portal interaction logic without external portal daemons, with deterministic D-Bus behavior and captured last request metadata.
- **Risks:** `on_handle_open_uri()` passes `open_file=TRUE` into `handle_request()` (appears inconsistent with method semantics); stored last-request fields are updated without locking while comments mark them mutex-protected.
- **Study notes:** Pattern for cancellable worker-thread D-Bus services in tests; explicit signal emission workaround for sender-sensitive `Response` signal is important.

### `sources/desktop/glib/gio/tests/fake-desktop-portal.h`
- **Purpose:** Public test helper API for creating/running/stopping fake desktop portal thread and querying last request data.
- **Important symbols/configuration:** `G_DECLARE_FINAL_TYPE(GFakeDesktopPortalThread, ...)`; `g_fake_desktop_portal_is_supported()`.
- **Dependencies:** GLib/GObject type system.
- **Integration role:** Stable interface consumed by other gio tests.
- **Risks:** Header marks return values nullable, so callers must null-check.
- **Study notes:** Keep lifecycle strict: `new()` -> `run()` -> use -> `stop()` -> unref.

### `sources/desktop/glib/gio/tests/fake-document-portal.c`
- **Purpose:** Stub `org.freedesktop.portal.Documents` implementation sufficient for `g_document_portal_add_documents`-related tests.
- **Important symbols/configuration:** `GFakeDocumentPortalThread`; handlers `on_handle_get_mount_point()` and `on_handle_add_full()`; app-id toggles (`NO_CREATE_DIR`, `NO_CREATE_FILE`) alter fake document materialization.
- **Dependencies:** GDBus generated skeleton (`fake-document-portal-generated.h`), `GUnixFDList`, filesystem ops (`g_dir_make_tmp`, `g_mkdir`, `g_file_*`), cancellable main-context loop.
- **Integration role:** Simulates document portal mount/document-id behavior and cleanup in-process for deterministic test coverage.
- **Risks:** `app_id` is declared nullable, but later `g_str_equal(self->app_id, ...)` is used unguarded; potential null misuse if callers pass `NULL`. Cleanup assumes created artifacts match tracked list.
- **Study notes:** Useful example of end-to-end fake portal: create temp mount, expose D-Bus API, synthesize doc IDs, tear down all generated files.

### `sources/desktop/glib/gio/tests/fake-document-portal.h`
- **Purpose:** API surface for fake document portal thread control and mount-point query.
- **Important symbols/configuration:** App-ID constants to force special behavior; `g_fake_document_portal_thread_get_mount_point()`.
- **Dependencies:** GLib/GObject.
- **Integration role:** Shared test utility contract for portal-dependent file/document tests.
- **Risks:** Mount point accessor only valid after `run()`.
- **Study notes:** Constants encode behavior switches instead of extra flags, simplifying test parametrization.

### `sources/desktop/glib/gio/tests/fake-service-name.c`
- **Purpose:** Minimal D-Bus service owning `org.gtk.GDBus.FakeService` with a single `Quit` method.
- **Important symbols/configuration:** Inline introspection XML; `incoming_method_call()` quits global main loop on `Quit`.
- **Dependencies:** `g_bus_own_name()`, object registration via `GDBusInterfaceVTable`.
- **Integration role:** Test fixture process for service-name ownership and method-invocation scenarios.
- **Risks:** Global loop/introspection state; intentionally tiny interface (not general-purpose).
- **Study notes:** Clear template for ultra-light fake service binaries used by integration tests.

### `sources/desktop/glib/gio/tests/fdo-notification-backend.c`
- **Purpose:** Tests `GFdoNotificationBackend` construction and handling of `ActionInvoked` D-Bus signals.
- **Important symbols/configuration:** `construct_backend()` manually mirrors private backend init; mock notification daemon built with custom `GDBusInterfaceInfo`; forces backend via env `GNOTIFICATION_BACKEND=freedesktop`.
- **Dependencies:** Private headers (`gio/giomodule-priv.h`, `gio/gnotificationbackend.h`), `GTestDBus`, GAction.
- **Integration role:** Validates glue between GLib notifications and freedesktop notification daemon semantics (including action parsing/validation).
- **Risks:** Coupled to private/internal type name (`"GFdoNotificationBackend"`), so brittle against internal refactors.
- **Study notes:** Strong negative testing of malformed action strings; demonstrates how to emulate daemon-side method/signals in tests.

### `sources/desktop/glib/gio/tests/file-enumerator.c`
- **Purpose:** Ensures `GFileEnumerator` closes exactly once on dispose.
- **Important symbols/configuration:** Custom subclass `TestFileEnumerator` overriding `close_fn`, counter `n_times_closed`.
- **Dependencies:** GObject type system, `GFileEnumerator` base behavior.
- **Integration role:** Regression test for dispose/close idempotency contract.
- **Risks:** Very focused; only checks close-count behavior, not enumeration semantics.
- **Study notes:** Minimal subclassing harness for verifying virtual method invocation paths.

### `sources/desktop/glib/gio/tests/file-thumbnail.c`
- **Purpose:** Tests thumbnail attribute resolution on `GFileInfo` for valid/failed/unknown sizes and priority ordering.
- **Important symbols/configuration:** `THUMBNAILS_ATTRIBS` query list, size order (`normal`, `large`, `x-large`, `xx-large`), fake thumbnail creation by copying source file into cache paths.
- **Dependencies:** `GFile`, `GFileInfo`, checksum/URI-derived thumbnail basenames, test data (`thumbnails/valid.png`).
- **Integration role:** Validates thumbnail discovery policy and fallback behavior used by file metadata queries.
- **Risks:** Uses stub thumbnail generation (not real image validation), so tests path/selection logic more than thumbnail integrity.
- **Study notes:** Good map of how generic vs size-specific thumbnail attributes should appear/disappear across state transitions.

### `sources/desktop/glib/gio/tests/file.c`
- **Purpose:** Large integration suite for `GFile` APIs: path/URI basics, async I/O flows, replace/copy/move semantics, symlink behavior, metadata/content type/default handler, measure, writev, >4GB loading, and cancellation/error cases.
- **Important symbols/configuration:** Many test helpers (`create_test_file()`, `check_test_file()`, async callbacks); heavy platform gating (`G_OS_UNIX`, `__linux__`, slow-test checks); `G_TEST_OPTION_ISOLATE_DIRS`; external dependency check for `update-desktop-database`.
- **Dependencies:** Broad GIO surface (`GFile`, streams, monitors, app info, cancellables), Unix syscalls (`mknod`, `chmod`, `umask`, `ftruncate`, symlink ops), desktop MIME tooling.
- **Integration role:** Core regression coverage for local-file backend correctness and cross-API consistency.
- **Risks:** Very complex/stateful; some tests rely on timing/events and can be flaky on specific monitor backends; Linux-only matrices reduce cross-platform signal. Potential code issue: `test_copy_async_cb()` uses `g_file_move_finish()` although callback is used for copy async closures.
- **Study notes:** The replace-matrix section is the key behavior spec for `g_file_replace{,_readwrite}` across file types, permissions, backup flags, and symlink modes.

### `sources/desktop/glib/gio/tests/fileattributematcher.c`
- **Purpose:** Verifies canonicalization and subtraction semantics of `GFileAttributeMatcher`.
- **Important symbols/configuration:** Table-driven tests for exact round-trip, dedup/ordering normalization, and matcher subtraction outcomes.
- **Dependencies:** `g_file_attribute_matcher_new()`, `to_string()`, `subtract()`.
- **Integration role:** Protects attribute-query planning logic used throughout file info requests.
- **Risks:** Pure string-level semantics; no backend interaction coverage.
- **Study notes:** Encodes authoritative behavior for wildcard precedence (`*`, `a::*`) and deterministic ordering.

### `sources/desktop/glib/gio/tests/filenamecompleter.c`
- **Purpose:** Tests `GFilenameCompleter` results and suffixes for mixed file/dir sets with `dirs_only` on/off.
- **Important symbols/configuration:** `create_files()`, `FilenameCompleterTestCase`, asynchronous completion wait via `got-completion-data` signal and `GMainLoop`; locale forced to `C`.
- **Dependencies:** Home-dir filesystem setup, `GFilenameCompleter`, GLib string-vector utilities.
- **Integration role:** Ensures deterministic completion behavior and suffix logic for interactive filename completion.
- **Risks:** Writes under test home directory (mitigated by isolated test dirs); assumes async completion signal arrives as expected.
- **Study notes:** Useful pattern for testing async completion providers: trigger query once, wait for signal, then assert stable results.

