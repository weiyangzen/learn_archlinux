# Research: sources/desktop/glib/m4macros/glib-gettext.m4

Source group: `group-009911-ecf8ba648188`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/glib/m4macros/glib-2.0.m4`

- **Purpose**
  - Defines `AM_PATH_GLIB_2_0`, a compatibility macro to locate GLib (and optional submodules) via `pkg-config`, export compiler/linker flags, and sanity-check headers vs runtime libs.

- **Important symbols/configuration**
  - `AM_PATH_GLIB_2_0([MINIMUM-VERSION], [ACTION-IF-FOUND], [ACTION-IF-NOT-FOUND], [MODULES])`.
  - `--disable-glibtest` controls whether a compiled test binary is run.
  - Output vars: `GLIB_CFLAGS`, `GLIB_LIBS`, plus tool paths `GLIB_GENMARSHAL`, `GOBJECT_QUERY`, `GLIB_MKENUMS`, `GLIB_COMPILE_RESOURCES`.
  - Module expansion logic maps `MODULES` entries (`gmodule`, `gobject`, `gthread`, `gio*`) into pkg-config requirements.

- **Dependencies**
  - Requires `pkg.m4`/`PKG_PROG_PKG_CONFIG` and `pkg-config` (>=0.16 runtime check).
  - Depends on Autoconf compile/run probes (`AC_RUN_IFELSE`, `AC_LINK_IFELSE`), shell tools (`sed`), and GLib headers/libs.

- **Integration role**
  - Central configure-time gate for GLib consumers; provides both build flags and auxiliary GLib tooling paths.
  - Detects uninstalled `.pc` usage and suppresses runtime probe in that case.
  - On failure, clears exported GLib vars and executes caller-supplied fallback action.

- **Risks**
  - Runtime probe (`AC_RUN_IFELSE`) is fragile for cross-compilation and non-runnable build environments; cross builds are “assumed OK”.
  - Version parsing assumes `X.Y.Z` numeric format; unusual version strings can misbehave.
  - Error guidance references legacy practices (`LD_LIBRARY_PATH`, `ld.so.conf`, old ftp URL).

- **Study notes**
  - This macro mixes modern pkg-config checks with legacy runtime validation; modernization likely means relying on `PKG_CHECK_MODULES` only and avoiding execute-time tests.
  - Useful for understanding historical GLib build expectations in Autotools-based downstreams.

---

### FILE: `sources/desktop/glib/m4macros/glib-gettext.m4`

- **Purpose**
  - Provides GLib-specific gettext/NLS bootstrap macros, preferring system gettext (libc or external `libintl`) and generating PO build wiring.

- **Important symbols/configuration**
  - Private macro namespace via `glib_DEFUN`/`glib_REQUIRE` to avoid aclocal collisions.
  - Core macros:
    - `GLIB_LC_MESSAGES`: checks `LC_MESSAGES`.
    - `GLIB_PATH_PROG_WITH_TEST`: find program with custom validation.
    - `glib_gt_INTL_MACOSX`: CoreFoundation gettext-related API detection + `INTL_MACOSX_LIBS`.
    - `GLIB_WITH_NLS`: main gettext capability detection and tool setup.
    - `GLIB_GNU_GETTEXT` (via `AU_DEFUN`): high-level deprecated entrypoint.
    - `GLIB_DEFINE_LOCALEDIR`: computes compile-time locale dir define.
    - `GLIB_RUN_PROG`: helper to feed temp input file to a program.
  - Key outputs/substitutions: `USE_NLS`, `INTLLIBS`, `CATOBJEXT`, `DATADIRNAME`, `POSUB`, `GMOFILES`, `POFILES`, `CATALOGS`, `MSGFMT_OPTS`, `MKINSTALLDIRS`.

- **Dependencies**
  - Autoconf 2.53+ and many classic probes (`AC_TRY_LINK`, `AC_CHECK_LIB`, `AC_OUTPUT_COMMANDS`).
  - libc/libintl/iconv feature availability.
  - GNU gettext toolchain (`msgfmt`, `gmsgfmt`, `xgettext`) and `po/POTFILES.in`.

- **Integration role**
  - Decides whether gettext is available and where it comes from (libc vs `-lintl`), then configures PO catalog generation/install behavior.
  - Filters `LINGUAS` from `ALL_LINGUAS`, computes catalog file list, and emits `po/POTFILES` used by `po/Makefile`.
  - Exposes public aliases (`AM_GLIB_GNU_GETTEXT`, `AM_GLIB_DEFINE_LOCALEDIR`) outside GLib’s internal configure context.

- **Risks**
  - Uses deprecated Autoconf constructs (`AC_TRY_LINK`, `AC_OUTPUT_COMMANDS`) and legacy shell patterns; portability/maintenance risk on newer toolchains.
  - Heuristic checks for tool behavior (`grep` on help output) can be brittle across gettext versions/locales.
  - Macro itself marks `GLIB_GNU_GETTEXT` as deprecated in favor of upstream gettext flow.
  - Complex libc/libintl preference logic can produce subtle platform-specific outcomes.

- **Study notes**
  - This is effectively a vendored/trimmed gettext integration layer with GLib-specific policy (“never use included libintl”).
  - Good candidate area when auditing migration from legacy autotools i18n plumbing to newer gettext/autopoint conventions.

---

### FILE: `sources/desktop/glib/m4macros/gsettings.m4`

- **Purpose**
  - Defines `GLIB_GSETTINGS`, an Autotools macro that installs/validates GSettings schemas and optionally compiles `gschemas.compiled` during install/uninstall.

- **Important symbols/configuration**
  - `--disable-schemas-compile` sets `GSETTINGS_DISABLE_SCHEMAS_COMPILE=1`.
  - Substituted vars: `gsettingsschemadir` (`${datadir}/glib-2.0/schemas`), `GLIB_COMPILE_SCHEMAS`, `GSETTINGS_RULES`.
  - Cross-compile branch:
    - native: `PKG_CHECK_VAR(... gio-2.0 glib_compile_schemas)`
    - cross: `AC_PATH_PROG(glib-compile-schemas)`
  - Embedded Automake rule block (`GSETTINGS_RULES`) adds:
    - validation target `%.gschema.valid` using `--strict --dry-run`
    - install/uninstall hooks for schema XML and enum XML
    - optional enum XML generation via `glib-mkenums` when `gsettings_ENUM_NAMESPACE` is set.
  - Helper `_GSETTINGS_SUBST` does `AC_SUBST` and optionally `_AM_SUBST_NOTMAKE`.

- **Dependencies**
  - `pkg.m4` (`PKG_PROG_PKG_CONFIG`), `gio-2.0` pkg-config metadata.
  - Runtime tool availability: `glib-compile-schemas`, `glib-mkenums`.
  - Automake variables/hooks (`all-am`, `install-data-am`, `uninstall-am`, `AM_V_GEN`, `MKDIR_P`, `INSTALL_DATA`).

- **Integration role**
  - Injects standardized schema lifecycle rules into project Makefiles from `configure.ac`.
  - Ensures schema files are validated before build completion and correctly installed/removed.
  - Recompiles schema cache when appropriate (not disabled and not staging via `DESTDIR`).

- **Risks**
  - Behavior hinges on make-variable conventions (`gsettings_SCHEMAS`, enum vars); missing definitions can silently reduce coverage.
  - Install/uninstall cache recompilation is skipped in `DESTDIR` and disabled modes; packaging pipelines must handle final compilation.
  - Inline shell/Make quoting is dense and easy to break during edits.

- **Study notes**
  - This macro is primarily build-system glue: high leverage for distro/package correctness, low algorithmic complexity.
  - When auditing failures, inspect expanded `GSETTINGS_RULES` in generated `Makefile` and verify `GLIB_COMPILE_SCHEMAS` resolution path first.

