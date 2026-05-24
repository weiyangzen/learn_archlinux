# Research: sources/desktop/glib/gio/tests/static-link/meson.build

Source group: `group-009811-e062e5017b83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/gio/tests/static-link/app.c`

- **Purpose**
  - Minimal runtime smoke test for static linking against GIO: create a `GApplication`, then cleanly unref and exit.

- **Important symbols / configuration**
  - `g_application_new(NULL, 0)`: constructs a `GApplication` with no application ID and default flags.
  - `g_object_unref(app)`: verifies normal object lifecycle and pulls in GObject/GIO symbol usage.
  - `main(int argc, char *argv[])`: arguments are unused; this is intentionally tiny and link-focused.

- **Dependencies**
  - Header-level dependency: `<gio/gio.h>`.
  - Implies linkage to GIO and transitive GLib/GObject pieces required for `GApplication` and object refcounting.

- **Integration role**
  - Acts as the executable payload for the static-link test project defined in sibling `meson.build`.
  - Confirms the installed static GIO artifacts are usable in a consumer project, not just in-tree builds.

- **Risks / limitations**
  - Very shallow coverage: validates basic construction/destruction only.
  - Passing `NULL` application ID may avoid behavior paths tied to registered app IDs.
  - Does not assert behavior beyond process exit success.

- **Study notes**
  - Good example of a “linkability canary”: minimal code chosen to force key symbols at link/load time.
  - If this fails, likely causes are static package availability, missing transitive libs, or linker flags/toolchain setup.

## FILE: `sources/desktop/glib/gio/tests/static-link/meson.build`

- **Purpose**
  - Defines a standalone Meson test project that statically links to installed `gio-2.0` and runs the tiny app.

- **Important symbols / configuration**
  - `project('test-static-link', 'c')`: isolated C project for external-consumer style validation.
  - `dependency('gio-2.0', static : true)`: critical setting; explicitly requests static linkage.
  - `executable('test-static-link', 'app.c', ...)`: builds test binary.
  - `test('test-static-link', app)`: executes binary as pass/fail check.

- **Dependencies**
  - Meson build system and a discoverable `gio-2.0` pkg-config dependency with static artifacts installed.
  - Transitive static dependencies must also be resolvable by the linker.

- **Integration role**
  - Serves as fixture consumed by higher-level test orchestration (comment references `gio/tests/static-link.py`).
  - Validates install-time/static-link contract for downstream users.

- **Risks / limitations**
  - Environment-sensitive: static linking often fails due to distro packaging choices (missing `*.a`, incomplete `Libs.private` metadata).
  - Can be toolchain/linker specific.
  - Doesn’t test feature correctness; only build+run viability.

- **Study notes**
  - This is a packaging/integration regression guard more than a functional unit test.
  - The explicit comment indicates intended coupling with an external test harness, so failures should be triaged with install/package context first.

