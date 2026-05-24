# Research: sources/base-system/util-linux/liblastlog2/src/liblastlog2.sym

Source group: `group-009257-9255c7107ca6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/liblastlog2/src/.gitignore`
- Purpose: Ignores generated public header `lastlog2.h` in source tree.
- Important symbols/configuration: Single entry `lastlog2.h` confirms header is produced at build time, not maintained manually.
- Dependencies: Tied to autotools/header templating flow (`lastlog2.h.in` -> generated `lastlog2.h`).
- Integration role: Prevents generated API artifact from polluting VCS diffs.
- Risks: If generation fails, consumers may not notice until compile/install stage because header is not tracked.
- Study notes: Cross-check generation rule in configure/automake pipeline when debugging missing header issues.

### `sources/base-system/util-linux/liblastlog2/src/Makemodule.am`
- Purpose: Defines build/install/test rules for `liblastlog2` shared library and its headers/tests.
- Important symbols/configuration:  
  - `nodist_lastlog2inc_HEADERS = liblastlog2/src/lastlog2.h` (generated header installed).  
  - `liblastlog2_la_SOURCES` includes `lastlog2.c` and private header `lastlog2P.h`.  
  - `liblastlog2_la_LIBADD = $(SQLITE3_LIBS)` and include paths for generated/internal headers.  
  - Optional symbol versioning via `liblastlog2.sym` when `HAVE_VSCRIPT`.  
  - Test programs gated by `BUILD_LIBLASTLOG2_TESTS`, with static linking and explicit per-test source wiring.  
  - Install/uninstall hooks relocate `liblastlog2.so*` from `$(usrlib_execdir)` to `$(libdir)` and rewrite symlink.
- Dependencies: SQLite3, libtool/autotools vars (`SOLIB_*`, `VSCRIPT_*`, `LDADD`), POSIX shell tools in hooks (`mv`, `readlink`, `sed`, `ln`).
- Integration role: Build-system contract between source, ABI map, installed headers, and regression tests.
- Risks:  
  - Hook logic assumes specific SONAME/symlink layout; packaging differences can break relocation.  
  - Static test linking may mask runtime shared-library issues.  
  - Comment typo at endif (`BUILD_LIBLIBLASTLOG2_TESTS`) could confuse maintenance (guard itself is correct).
- Study notes: Validate how top-level configure sets `ul_liblastlog2_incdir`, `usrlib_execdir`, and `HAVE_VSCRIPT` on target distros.

### `sources/base-system/util-linux/liblastlog2/src/lastlog2.c`
- Purpose: Implements the liblastlog2 API over SQLite, including CRUD operations, iteration callbacks, legacy import, and journal-mode controls.
- Important symbols/configuration:  
  - `LASTLOG2_BUSY_TIMEOUT` (3000 ms) applied via `sqlite3_busy_timeout`.  
  - Context lifecycle: `ll2_new_context`, `ll2_unref_context` with optional custom DB path.  
  - Core DB helpers: `open_database_ro`, `open_database_rw`, `read_entry`, `write_entry`, `remove_entry`.  
  - Public operations: `ll2_read_entry`, `ll2_write_entry`, `ll2_update_login_time`, `ll2_read_all`, `ll2_remove_entry`, `ll2_rename_user`, `ll2_import_lastlog`.  
  - Journal-mode API: whitelist in `valid_journal_modes`, `ll2_set_journal_mode`, `ll2_get_journal_mode`.
- Dependencies: SQLite3 C API, legacy `<lastlog.h>` and passwd DB APIs (`getpwent` family), util-linux helper `mem2strcpy` from `strutils.h`, standard libc memory/string/error/time/stat functionality.
- Integration role: Runtime backend used by util-linux/PAM consumers for last-login persistence and migration from old binary `lastlog`.
- Risks:  
  - Ownership contract is strict: caller must free returned strings (`tty`, `rhost`, `pam_service`, `mode`, and error strings); easy leak risk in consumers.  
  - `ll2_update_login_time`/`ll2_rename_user` depend on prior row existence; no upsert behavior there.  
  - `ll2_import_lastlog` iterates entire passwd database and trusts file layout compatibility; platform/structure differences may affect migration correctness.  
  - Some paths pass `NULL` text into SQLite bindings (e.g., PAM service in import); behavior is valid but should be tested against schema expectations.
- Study notes:  
  - Error model mixes `-1`, `-ENOMEM`, and `-ENOENT` (not uniformly documented in all comments).  
  - Good place for focused tests: callback conversion errors, busy DB handling, and journal-mode verification fallback cases.

### `sources/base-system/util-linux/liblastlog2/src/lastlog2.h.in`
- Purpose: Public API template header for liblastlog2; configure substitutes version macros and path constants.
- Important symbols/configuration:  
  - Version macros: `LIBLASTLOG2_VERSION`, `*_MAJOR/MINOR/PATCH`.  
  - `LL2_DEFAULT_DATABASE` based on `_PATH_LOCALSTATEDIR`.  
  - Opaque `struct ll2_context`; exported function prototypes for context, read/write/update/remove/rename/import, and journal mode APIs.
- Dependencies: `stdint.h`, configured path/version substitutions, C/C++ interop guards.
- Integration role: Stable consumer-facing contract installed into `includedir/liblastlog2`.
- Risks:  
  - Comments mostly state returns `0/-ENOMEM/-1`, but implementation also returns `-ENOENT` in some flows (not fully reflected here).  
  - ABI/API expansion requires synchronized symbol map updates (`liblastlog2.sym`) and versioning discipline.
- Study notes: Track generated `lastlog2.h` in build artifacts to confirm substitution values on each packaging target.

### `sources/base-system/util-linux/liblastlog2/src/lastlog2P.h`
- Purpose: Private internal header defining concrete `ll2_context` layout.
- Important symbols/configuration: `struct ll2_context { char *lastlog2_path; };`
- Dependencies: Includes public `lastlog2.h` for shared declarations and types.
- Integration role: Separates opaque public type from internal representation used by implementation.
- Risks: Any field changes can impact internal assumptions across compilation units; keep private header out of external install set.
- Study notes: Minimal private state suggests easy extension path (flags/options) but future ABI should keep opacity boundary intact.

### `sources/base-system/util-linux/liblastlog2/src/liblastlog2.sym`
- Purpose: GNU ld version script defining exported symbols and ABI version namespaces.
- Important symbols/configuration:  
  - `LIBLASTLOG2_2_40` exports initial API set and hides everything else (`local: *;`).  
  - `LIBLASTLOG2_2_43` adds `ll2_set_journal_mode` and `ll2_get_journal_mode`, inheriting from `LIBLASTLOG2_2_40`.
- Dependencies: Activated by build flags (`HAVE_VSCRIPT`, linker support) from automake config.
- Integration role: Preserves backward-compatible symbol versioning for downstream binaries.
- Risks: Forgetting to add new public functions here can create accidental non-export or unversioned ABI drift.
- Study notes: Compare this map against header prototypes during release reviews to catch export/version mismatches early.

