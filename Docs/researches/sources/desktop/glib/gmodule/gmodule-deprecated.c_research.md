# Research: sources/desktop/glib/gmodule/gmodule-deprecated.c

Source group: `group-009896-a9dc43ee8292`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gmodule/AUTHORS`
- **Purpose:** Minimal attribution file for this subcomponent.
- **Important symbols/config:** None.
- **Dependencies:** None (metadata only).
- **Integration role:** Documents original authorship (`Tim Janik`) for gmodule history/provenance.
- **Risks:** Attribution can become incomplete if not kept in sync with real contributors.
- **Study notes:** Compare with top-level GLib `AUTHORS`/`ChangeLog` for broader contributor context.

## `sources/desktop/glib/gmodule/COPYING`
- **Purpose:** Full text of **GNU LGPL v2.1** license governing this library code.
- **Important symbols/config:** Legal terms include conditions for redistribution, relinking, source/object availability, and no-warranty clauses.
- **Dependencies:** Not code-dependent, but applies to all distributed artifacts built from this directory.
- **Integration role:** Sets legal contract for using/modifying/distributing GModule (especially dynamic linking scenarios).
- **Risks:** Packaging/distribution non-compliance risk (missing license text, missing relinkable objects where required, incompatible proprietary constraints).
- **Study notes:** For engineering decisions, focus on Sections 5–6 (linking and executable distribution obligations).

## `sources/desktop/glib/gmodule/gmodule-ar.c`
- **Purpose:** AIX archive-based backend for dynamic module loading (`G_MODULE_IMPL_AR`).
- **Important symbols/config:** `__AR_BIG__`, `_g_module_open/_self/_close/_symbol`, `_g_module_get_member()`, `RTLD_MEMBER`.
- **Dependencies:** AIX headers/APIs (`<ar.h>`, `dlopen/dlsym/dlclose`), low-level file I/O (`open/read/lseek/close`), GLib alloc/string/error helpers.
- **Integration role:** Included by `gmodule.c` as platform implementation when Meson selects AR mode.
- **Risks:** Assumes archive/member header parsing succeeds; malformed archives or format drift can break member resolution. Limited error specificity beyond `dlerror`.
- **Study notes:** Key behavior is constructing `file.a(member)` so AIX `dlopen()` can load the first member from an archive.

## `sources/desktop/glib/gmodule/gmodule-deprecated.c`
- **Purpose:** Houses deprecated module path construction logic (`_g_module_build_path`) used by deprecated public API.
- **Important symbols/config:** `GLIB_DISABLE_DEPRECATION_WARNINGS`, `G_MODULE_SUFFIX`, Cygwin/MSYS prefixes (`cyg`/`msys-`).
- **Dependencies:** GLib string utilities; compile-time backend gating: only for `G_MODULE_IMPL_AR` or `G_MODULE_IMPL_DL`.
- **Integration role:** Keeps legacy `g_module_build_path()` behavior alive while core loader moved to smarter `g_module_open()` search flow.
- **Risks:** Deprecated path heuristics are platform-fragile (prefix/suffix assumptions), exactly why API is deprecated.
- **Study notes:** Cygwin logic is more nuanced than Unix: accepts existing `cyg`/`msys-` or `lib` prefixes before adding defaults.

## `sources/desktop/glib/gmodule/gmodule-dl.c`
- **Purpose:** POSIX `dlopen` backend (`G_MODULE_IMPL_DL`) for Unix-like systems.
- **Important symbols/config:** Fallback defs for `RTLD_*`, `G_MODULE_HAVE_DLERROR`, optional `G_MODULE_BROKEN_RTLD_GLOBAL`, `DLERROR_IS_THREADSAFE`, `CYGWIN_WORKAROUND`.
- **Dependencies:** `<dlfcn.h>`, GLib locking/error APIs, optional Cygwin+Win32 toolhelp APIs for symbol fallback.
- **Integration role:** Provides backend ops (`_g_module_open/_self/_close/_symbol`) consumed by generic module management in `gmodule.c`.
- **Risks:** `dlerror()` thread-safety varies by libc; code guards only uClibc with explicit lock. Platform-specific branches (`ANDROID`, `NetBSD`, Cygwin fallback) are correctness hotspots.
- **Study notes:** `_g_module_symbol()` clears prior `dlerror()` first, then checks post-`dlsym` error text to distinguish NULL-symbol vs real lookup failure.

## `sources/desktop/glib/gmodule/gmodule-win32.c`
- **Purpose:** Native Windows dynamic loader backend (`LoadLibraryW`/`GetProcAddress`).
- **Important symbols/config:** `set_error()`, `null_module_handle` sentinel for main module, UWP branch (`LoadPackagedLibrary`), `_g_module_build_path` (`.dll` handling).
- **Dependencies:** Win32 API (`windows.h`, `tlhelp32.h`), GLib UTF-16 conversion and error formatting helpers.
- **Integration role:** Backend selected when Meson chooses `G_MODULE_IMPL_WIN32`; plugged into `gmodule.c`.
- **Risks:** Toolhelp snapshot enumeration can be brittle/racy (`ERROR_BAD_LENGTH` retries). Main-module symbol fallback behavior differs from Unix semantics.
- **Study notes:** Explicit compile-time guard rejects Cygwin for this backend (`#error`), forcing Cygwin users to `gmodule-dl.c`.

## `sources/desktop/glib/gmodule/gmodule.c`
- **Purpose:** Core cross-platform GModule API implementation and module lifecycle manager.
- **Important symbols/config:** `struct _GModule`, global module list, `main_module`, TLS error store (`GPrivate`), global recursive lock (`GRecMutex`), debug flags (`resident-modules`, `bind-now-modules`), `parse_libtool_archive()`.
- **Dependencies:** GLib core (`GError`, scanner, threading, filesystem helpers), generated `gmoduleconf.h`, and one backend C file included by `G_MODULE_IMPL`.
- **Integration role:** Central orchestrator; backends provide low-level load/symbol primitives, this layer handles caching, refcounting, init/unload hooks, error shaping, filename resolution, and API semantics.
- **Risks:** Complex filename search order and libtool parsing can produce surprising resolution behavior; lock-order warning in docs indicates constructor-time misuse risk; backend/platform edge cases (notably Android/RTLD_DEFAULT) require special handling.
- **Study notes:** `g_module_open_full()` is the key flow to trace end-to-end (name resolution → open → dedupe by handle → `g_module_check_init` → unload hook wiring).

## `sources/desktop/glib/gmodule/gmodule.h`
- **Purpose:** Public API surface and ABI macros for dynamic module loading.
- **Important symbols/config:** `G_MODULE_EXPORT/IMPORT`, `GModuleFlags`, `GModuleError`, function declarations (`g_module_open_full`, `g_module_symbol`, etc.), deprecation marker for `g_module_build_path`.
- **Dependencies:** GLib base headers and generated visibility header (`gmodule-visibility.h`).
- **Integration role:** Contract boundary for users of libgmodule; mirrors behavior implemented in `gmodule.c`.
- **Risks:** Export/import macros and symbol visibility differ by toolchain/platform; misuse can hide symbols unexpectedly.
- **Study notes:** API evolution signal: `g_module_open_full()` + `GError` supersedes older error patterns and deprecated path-building helper.

## `sources/desktop/glib/gmodule/gmoduleconf.h.in`
- **Purpose:** Configure-time template producing `gmoduleconf.h` with backend/feature macros.
- **Important symbols/config:** `G_MODULE_IMPL_*`, `G_MODULE_HAVE_DLERROR`, `G_MODULE_NEED_USCORE`, `G_MODULE_BROKEN_RTLD_GLOBAL`.
- **Dependencies:** Meson configure substitution (`@...@` values).
- **Integration role:** Compile-time switchboard consumed by `gmodule.c` and backends to select implementation and compatibility paths.
- **Risks:** Wrong configure detection leads to incorrect backend or symbol-resolution behavior across platforms.
- **Study notes:** `G_MODULE_IMPL` controls which backend `.c` file is text-included into `gmodule.c`.

## `sources/desktop/glib/gmodule/meson.build`
- **Purpose:** Build logic for detecting module-loading backend and producing/installing `libgmodule-2.0`.
- **Important symbols/config:** Backend selection by `host_system`; runtime probe for underscore-prefixed symbols; `dlerror` function detection; generation of `gmoduleconf.h`; pkg-config outputs (`gmodule-no-export-2.0`, `gmodule-export-2.0`, `gmodule-2.0`).
- **Dependencies:** Meson, compiler checks, `libdl_dep`, GLib build variables, optional Windows resource compilation.
- **Integration role:** Drives compile-time behavior for all source files above; exports dependency metadata for downstream projects.
- **Risks:** Cross-compilation assumptions (notably underscore prefix guess) may be wrong on unusual targets; backend auto-detection is critical to runtime correctness.
- **Study notes:** The build intentionally ships multiple pkg-config variants to control whether link flags include export-dynamic behavior.

