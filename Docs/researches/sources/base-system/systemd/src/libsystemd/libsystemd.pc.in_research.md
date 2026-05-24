# Research: sources/base-system/systemd/src/libsystemd/libsystemd.pc.in

Source group: `group-008686-fd3e87251f87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/libsystemd/libsystemd.pc.in`

- **Purpose:** `pkg-config` template for consumers of `libsystemd`; rendered to `libsystemd.pc` during build.
- **Important symbols/config:** `prefix`, `exec_prefix`, `libdir`, `includedir` are templated (`{{...}}`) and substituted at build time; exported metadata is `Name`, `Description`, `URL`, `Version`, `Libs: -L${libdir} -lsystemd`, `Cflags: -I${includedir}`.
- **Dependencies:** Depends on template variable injection (via Jinja in Meson), and on final install layout for include/lib dirs.
- **Integration role:** Primary compiler/linker discovery contract for downstream projects using `pkg-config --cflags --libs libsystemd`.
- **Risks:** Bad variable substitution or wrong install prefix breaks downstream detection; minimal `Libs` line can surface static-link edge cases if transitive deps are not handled elsewhere.
- **Study notes:** Verify where `{{PROJECT_*}}`/path variables are defined and whether static/private linker flags are intentionally omitted from this public `.pc`.

---

### `sources/base-system/systemd/src/libsystemd/libsystemd.sym`

- **Purpose:** Linker version script defining the public ABI surface and symbol-version history for shared `libsystemd`.
- **Important symbols/config:**  
  - Version nodes from `LIBSYSTEMD_209` through `LIBSYSTEMD_261`.  
  - Subsystem-grouped exports (`sd-journal`, `sd-daemon`, `sd-id128`, `sd-login`, later `sd-bus`, `sd-event`, `sd-device`, `sd-json`, `sd-varlink`, etc.).  
  - Inheritance chain (`} LIBSYSTEMD_xxx;`) preserves compatibility across releases.  
  - `local: *;` hides everything not explicitly exported.
- **Dependencies:** Requires linker support for GNU-style symbol versioning and build wiring that applies this script to the shared library link step.
- **Integration role:** Canonical ABI contract for applications; also encodes the minimum symbol-version requirement per API addition.
- **Risks:**  
  - Missing new public function in this file keeps it private unintentionally.  
  - Exporting under wrong version node can break runtime compatibility expectations.  
  - Manual maintenance burden is high due to very large symbol list.
- **Study notes:** Track API growth by version node (notably large additions in `257+` for JSON/Varlink); cross-check with installed headers to detect export/header mismatches.

---

### `sources/base-system/systemd/src/libsystemd/meson.build`

- **Purpose:** Build orchestration for `libsystemd`: source aggregation, static library target, pkg-config generation, tests, and fuzzers.
- **Important symbols/config:**  
  - Source-set variables per subsystem (`sd_journal_sources`, `sd_bus_sources`, `sd_event_sources`, `sd_device_sources`, etc.), merged into `libsystemd_sources`.  
  - `generated_sources += audit_type_to_name` and inclusion into journal sources.  
  - `libsystemd_static = static_library('systemd_static', ...)` with `c_args : ['-fvisibility=default']`, `link_with : [libc_wrapper_static, libbasic_static]`, dependencies (`libm`, `libucontext`, `userspace`).  
  - `libsystemd_sym`/`libsystemd_sym_path` declared for symbol map usage.  
  - `static-libsystemd` option and derived `static_libsystemd_pic` toggle static/PIC behavior.  
  - `.pc` generation via `custom_target(... jinja2_cmdline ...)`.
  - Extensive `simple_tests`, `libsystemd_tests` (timeouts/manual/dependency overrides), plus fuzzers.
- **Dependencies:** Meson features (`files`, `static_library`, `custom_target`), Jinja2 CLI tool, optional external test deps (`seccomp`, `dbus`, `glib/gio/gobject`, `mount`, etc.), optional C++ compiler for one test.
- **Integration role:** Central composition point for what code ships in `libsystemd`, how developers consume it (`.pc`), and how behavior is validated (unit/manual/fuzz targets).
- **Risks:**  
  - Source list drift (new file not added, or stale file kept).  
  - Test coverage gaps if manual tests are not run in CI.  
  - Dependency-conditional tests can hide regressions in lean build environments.
- **Study notes:** Next pass should trace where shared-library target consumes `libsystemd_sym_path`, and how `static_libsystemd_pic` is used later in the build graph.

