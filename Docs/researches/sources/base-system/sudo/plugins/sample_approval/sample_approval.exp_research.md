# Research: sources/base-system/sudo/plugins/sample_approval/sample_approval.exp

Source group: `group-008319-ce20e37e62a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sample_approval/Makefile.in`

**Purpose**
Build/install recipe template (Autoconf `@...@` substitutions) for the `sample_approval` sudo approval plugin as a shared module (`sample_approval.la` → `.so`).

**Important symbols/configuration**
- Build inputs: `CC`, `CPP`, `LIBTOOL`, `CPPFLAGS`, `CFLAGS`, `LDFLAGS`, `LT_LDFLAGS`.
- Hardening/sanitizer knobs: `ASAN_*`, `PIE_*`, `HARDENING_*`.
- Install target path: `plugindir = @plugindir@`.
- Shared-export control:
  - `shlib_exp = sample_approval.exp`
  - generated: `sample_approval.map` (linker map) and `sample_approval.opt`.
- Primary target: `all: sample_approval.la`.
- Install guarded by `shlib_enable == yes`.
- Static-analysis targets: `splint`, `cppcheck`, `pvs-studio`.

**Dependencies**
- Source/object: `sample_approval.c` → `sample_approval.lo`.
- Links against `libsudo_util.la` (`$(top_builddir)/lib/util/libsudo_util.la`).
- Uses top-level scripts: `mkdep.pl`, `install-sh`, `mkinstalldirs`.

**Integration role**
- Produces a loadable sudo plugin module for the approval plugin interface.
- Ensures correct symbol visibility/exports via `.exp`-driven map/options.
- Hooks into project-wide build, install, clean, and analysis workflows.

**Risks**
- Install is conditional on shared-library enablement; plugin may silently not install if `shlib_enable` is off.
- Export list drift (`.exp` not matching C symbol) can break runtime loading.
- Time/security behavior is in C plugin, but build flags can materially change runtime safety/debuggability.

**Study notes**
- Compare generated `sample_approval.map`/`sample_approval.opt` with platform linker behavior.
- Verify actual installed artifact name/path under configured `plugindir`.
- Check how top-level `configure` populates hardening flags for distro builds.

---

## `sources/base-system/sudo/plugins/sample_approval/sample_approval.c`

**Purpose**
Reference implementation of a sudo **approval plugin** that allows sudo only during local business hours (Mon–Fri, 09:00–17:00 inclusive of 17:00 sharp only).

**Important symbols/configuration**
- Entry points:
  - `sample_approval_open(...)`
  - `sample_approval_close(void)`
  - `sample_approval_check(...)`
  - `sample_approval_show_version(int)`
- Exported plugin descriptor:
  - `sudo_dso_public struct approval_plugin sample_approval = {...}`
  - Uses `SUDO_APPROVAL_PLUGIN`, `SUDO_API_VERSION`.
- Global callback capture: `sudo_printf_t sudo_printf;` assigned from `plugin_printf` in `open`.
- Debug integration:
  - Parses `settings[]` for `debug_flags=` and `plugin_path=`.
  - Registers debug instance with `sudo_debug_register(...)`.
- Policy logic (`sample_approval_check`):
  - `time()` + `localtime_r()`
  - weekday check: `tm_wday` in `[1,5]`
  - hour check: allow 9:00 through 17:00:00, deny after 17:00 minute > 0.

**Dependencies**
- Sudo internal headers/APIs: `sudo_conf.h`, `sudo_debug.h`, `sudo_plugin.h`, `sudo_util.h`, etc.
- libc time APIs and thread-safe localtime conversion.
- Localization macro `U_()` for messages.

**Integration role**
- Loaded by sudo as an approval-stage plugin.
- Returns approval decision via `sample_approval_check` (`1` allow, `0` deny).
- Emits user-facing denial message via `sudo_printf(SUDO_CONV_ERROR_MSG, ...)`.

**Risks**
- Uses **local system time/timezone**; behavior changes with timezone/DST/admin clock changes.
- Hardcoded schedule; no holiday/calendar handling.
- `sudo_printf` is a global function pointer set during `open`; assumes lifecycle ordering is respected by host.
- Error path in `open` can deny plugin initialization if debug setup fails.

**Study notes**
- This is intentionally a sample; production approval policy likely needs external policy source and audit trail.
- Confirm exact sudo semantics for approval plugin return values and `errstr` handling against surrounding plugin framework.
- Boundary behavior is explicit: `17:00` allowed, `17:01+` denied.

---

## `sources/base-system/sudo/plugins/sample_approval/sample_approval.exp`

**Purpose**
Symbol export list for shared object build/linking.

**Important symbols/configuration**
- Contains single exported symbol: `sample_approval`.

**Dependencies**
- Consumed by `Makefile.in` to generate linker map/options (`sample_approval.map`, `sample_approval.opt`).

**Integration role**
- Ensures the plugin descriptor symbol is visible to sudo’s dynamic loader while other symbols stay local (per generated map rules).

**Risks**
- Renaming the C global plugin symbol without updating this file will break plugin discovery/loading.

**Study notes**
- Keep `.exp` synchronized with the `sudo_dso_public struct approval_plugin` variable name in C.


