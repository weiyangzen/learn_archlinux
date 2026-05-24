# Research: sources/base-system/e2fsprogs/lib/et/compile_et.sh.in

Source group: `group-001528-4fa3b3a37dd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/lib/et/Android.bp`
- **Purpose:** Soong build definition for Android packaging of `libext2_com_err`.
- **Important symbols/config:** `cc_library { name: "libext2_com_err" }`, broad availability flags (`host_supported`, `ramdisk_available`, `vendor_available`, `recovery_available`), `unique_host_soname: true`, Windows target enabled.
- **Dependencies:** Sources: `error_message.c`, `et_name.c`, `init_et.c`, `com_err.c`, `com_right.c`; header lib `libext2-headers`; defaults `e2fsprogs-defaults`.
- **Integration role:** Android-side equivalent of classic make/autotools build; exports headers and include dir for consumers.
- **Risks:** Divergence risk if Android source list/options drift from `Makefile.in`; cross-platform behavior differences (Windows enabled here).
- **Study notes:** Track this against upstream/non-Android build metadata when debugging ABI or missing symbol issues.

## FILE: `sources/base-system/e2fsprogs/lib/et/Makefile.in`
- **Purpose:** Autotools-era build/install/test script for `libcom_err` and `compile_et`.
- **Important symbols/config:** `OBJS` list, library metadata (`LIBRARY`, `ELF_*`, `BSDLIB_*`), generation of `compile_et` and `com_err.pc`, docs/manpage targets, `check` loop over `test_cases/*.et`.
- **Dependencies:** `@MCONFIG@` and `@MAKEFILE_*@` includes/macros, awk templates, texinfo toolchain, config substitutions.
- **Integration role:** Canonical non-Android build pipeline producing static/shared libs, script, headers, pkg-config metadata, docs.
- **Risks:** Legacy/macro-heavy make logic is easy to break; test harness depends on generated files and locale-sensitive tooling.
- **Study notes:** Good map of deliverables and install paths; use it to understand what “complete install” means beyond the library.

## FILE: `sources/base-system/e2fsprogs/lib/et/com_err.3`
- **Purpose:** Manpage documenting runtime API usage of `com_err`.
- **Important symbols/config:** `com_err`, `set_com_err_hook`, `reset_com_err_hook`, generated `initialize_XXXX_error_table`.
- **Dependencies:** Refers to `compile_et(1)`, `syslog(3)`, and header `<et/com_err.h>`.
- **Integration role:** User-facing contract for error reporting and hook-based redirection.
- **Risks:** Historical doc (1988) may not reflect newer compatibility/runtime details perfectly.
- **Study notes:** Captures intended usage pattern: register error tables early, then use `com_err` with contextual `whoami`.

## FILE: `sources/base-system/e2fsprogs/lib/et/com_err.c`
- **Purpose:** Core formatted error output implementation and hook dispatch.
- **Important symbols/config:** `default_com_err_proc`, global `com_err_hook`, `com_err_va`, `set_com_err_hook`, `reset_com_err_hook`; `COM_ERR_ATTR` format checks.
- **Dependencies:** `error_message()` from lookup layer, stdio/varargs, optional termios/unistd for CR/LF behavior.
- **Integration role:** Final presentation layer that combines module name + decoded error + formatted detail.
- **Risks:** Global hook is process-wide and unsynchronized; output formatting behavior differs by TTY/termios state.
- **Study notes:** `com_err()` self-heals null hook by restoring default before dispatch.

## FILE: `sources/base-system/e2fsprogs/lib/et/com_err.h`
- **Purpose:** Public API/types for com_err ecosystem.
- **Important symbols/config:** `errcode_t`, `struct error_table`, core APIs (`com_err`, `error_message`, add/remove/init functions), compatibility APIs (Heimdal and older com_err), GCC format attributes.
- **Dependencies:** `stdarg.h`, `stddef.h`; paired with `error_table.h` structures.
- **Integration role:** Single consumer-facing interface for both runtime reporting and table registration.
- **Risks:** Typedef uses `long`; ABI expectations depend on `long` width; duplicated include guard check is unusual but functional.
- **Study notes:** Header deliberately exposes compatibility surfaces, not just modern core APIs.

## FILE: `sources/base-system/e2fsprogs/lib/et/com_err.pc.in`
- **Purpose:** Template for pkg-config metadata.
- **Important symbols/config:** `Name: com_err`, `Cflags: -I${includedir}/et -I${includedir}`, `Libs: -L${libdir} -lcom_err`, `Libs.private: @SEM_INIT_LIB@`.
- **Dependencies:** Autoconf substitutions (`@prefix@`, version, sem init libs).
- **Integration role:** Lets downstream builds discover compile/link flags consistently.
- **Risks:** Incorrect substitution or install prefixes produce downstream build failures.
- **Study notes:** Private sem-init dependency hints at optional locking backend in `error_message.c`.

## FILE: `sources/base-system/e2fsprogs/lib/et/com_err.texinfo`
- **Purpose:** Extended design/usage manual for com_err and compile_et.
- **Important symbols/config:** Error code bit layout (24-bit table + 8-bit offset), generated `initialize_xxxx_error_table`, hook mechanism, coding conventions.
- **Dependencies:** Texinfo toolchain; content references historical UNIX/BSD behaviors.
- **Integration role:** Architectural rationale and semantics beyond manpage brevity.
- **Risks:** Marked draft/old version references; some examples/assumptions are historical.
- **Study notes:** Strong source for intent: library APIs should return errors; UI layer should format/report via `com_err`.

## FILE: `sources/base-system/e2fsprogs/lib/et/com_right.c`
- **Purpose:** Backward-compatibility helpers for Heimdal/Kerberos-style interfaces.
- **Important symbols/config:** `com_right`, `com_right_r`, `initialize_error_table_r`, `free_error_table`; local wrapper struct combining list node + table.
- **Dependencies:** `struct et_list`/`struct error_table`, stdlib/string.
- **Integration role:** Bridges generated/legacy consumers expecting Heimdal-compatible entry points.
- **Risks:** `com_right_r` writes `str[len-1]` unconditionally (caller must ensure `len>0`); list management is manual.
- **Study notes:** Duplicate-check in initializer uses pointer identity on `messages` to avoid duplicate insertion.

## FILE: `sources/base-system/e2fsprogs/lib/et/compile_et.1`
- **Purpose:** Manpage for `compile_et` source-to-C generator workflow.
- **Important symbols/config:** `.et` grammar (`error_table`, `error_code`, `end`), generation of `.c` and `.h`, naming `initialize_XXXX_error_table`.
- **Dependencies:** `com_err(3)` runtime, awk/sed-based current generator noted in BUGS.
- **Integration role:** Defines external authoring contract for error table definition files.
- **Risks:** Parser error recovery is explicitly weak.
- **Study notes:** Compatibility guidance: append codes instead of reordering/removing.

## FILE: `sources/base-system/e2fsprogs/lib/et/compile_et.sh.in`
- **Purpose:** Shell driver that runs awk templates to generate `<base>.h` and `<base>.c` from `.et`.
- **Important symbols/config:** `AWK=@AWK@`, template dir `@datadir@/et`, `--build-tree`, `_ET_DIR_OVERRIDE`, locale normalization to `C`, write-if-changed via `cmp`, outputs made read-only.
- **Dependencies:** `et_h.awk`, `et_c.awk`, sed/basename/cmp/chmod/mv.
- **Integration role:** Operational glue between developer `.et` files and compile-ready C artifacts.
- **Risks:** Uses legacy shell idioms; relies on environment (`ET_DIR`, template availability); `ROOT` derivation assumes `.et` suffix.
- **Study notes:** Locale reset is important for deterministic parser behavior/tests.

## FILE: `sources/base-system/e2fsprogs/lib/et/error_message.c`
- **Purpose:** Error code decoding, table lookup, dynamic table registration, optional debug/logging, and lock helpers.
- **Important symbols/config:** Globals `_et_list`, `_et_dynamic_list`; `error_message()`, `add_error_table()`, `remove_error_table()`, `add_to_error_table()`, `set_com_err_gettext()`, `safe_getenv()`, debug env `COMERR_DEBUG`/`COMERR_DEBUG_FILE`.
- **Dependencies:** `strerror`/sys errlist fallback, optional semaphore (`HAVE_SEM_INIT`), optional `prctl`/`secure_getenv`, `error_table_name()`.
- **Integration role:** Central resolver used by `com_err.c`; also runtime extension point for registering/removing tables.
- **Risks:** Fallback `"Unknown code ..."` buffer is thread-local only when `TLS` defined; dynamic list operations depend on lock availability; debug path uses env and file IO.
- **Study notes:** Table match masks base with `0xffffffL`, aligning with table-id-in-high-bits scheme.

## FILE: `sources/base-system/e2fsprogs/lib/et/error_table.h`
- **Purpose:** Internal table/list definitions and constants for code decomposition.
- **Important symbols/config:** `struct et_list`, extern `_et_list/_et_dynamic_list`, `ERRCODE_RANGE=8`, `BITS_PER_CHAR=6`, `error_table_name()`.
- **Dependencies:** Requires `struct error_table` and `errcode_t` from `com_err.h`.
- **Integration role:** Shared internal contract between generated table code and runtime lookup code.
- **Risks:** Include guard is minimal (`#ifndef _ET_H`) and not namespaced; relies on include ordering compatibility.
- **Study notes:** Constants encode the 8-bit per-table offset and 6-bit name-character packing assumptions.

## FILE: `sources/base-system/e2fsprogs/lib/et/et_c.awk`
- **Purpose:** Generates C source from `.et` definitions (message array, table struct, init functions).
- **Important symbols/config:** `c2n` mapping (A-Z/a-z/0-9/_ -> 1..63), base computation with high/low arithmetic to avoid awk precision limits, supports `prefix`/`index`, emits Heimdal-compatible init variant.
- **Dependencies:** Invoked by `compile_et.sh`; depends on `.et` grammar conventions.
- **Integration role:** Produces compile-time registration objects used by runtime lookup.
- **Risks:** Complex numeric workaround logic is fragile; parser tolerance is limited and line-format-sensitive.
- **Study notes:** Adds sentinel `0` in text array and deduplicates initialization by checking `et->table->msgs == text`.

## FILE: `sources/base-system/e2fsprogs/lib/et/et_h.awk`
- **Purpose:** Generates C header macros/constants from `.et` files.
- **Important symbols/config:** Same packed-base computation as `et_c.awk`; emits `#define` per error symbol, `ERROR_TABLE_BASE_*`, compatibility aliases (`init_*_err_tbl`, `*_err_base`), supports `prefix`/`index`.
- **Dependencies:** `compile_et.sh`, `.et` input schema, `<et/com_err.h>`.
- **Integration role:** Gives consumers stable symbolic constants and init declarations matching generated C.
- **Risks:** Arithmetic/precision and parser-format fragility mirror `et_c.awk`; typo-like variables (`cur_low/cur_high`) in underflow branches are suspicious legacy artifacts.
- **Study notes:** Symbol numbering is sequential from computed base; `index` can create reserved gaps.

## FILE: `sources/base-system/e2fsprogs/lib/et/et_name.c`
- **Purpose:** Converts encoded table base into human-readable short table name.
- **Important symbols/config:** `char_set` mapping, `error_table_name(errcode_t num)`, uses `ERRCODE_RANGE` and `BITS_PER_CHAR`.
- **Dependencies:** `error_table.h` constants and encoding scheme.
- **Integration role:** Used in unknown-error formatting and diagnostics (`error_message`/debug output).
- **Risks:** Uses static global `buf[6]` (not thread-safe/reentrant).
- **Study notes:** Decoding strips zero chunks, yielding variable-length names.

## FILE: `sources/base-system/e2fsprogs/lib/et/init_et.c`
- **Purpose:** Legacy initializer to add raw message/base/count table into dynamic list.
- **Important symbols/config:** `init_error_table(const char * const *msgs, long base, int count)`, local wrapper struct embedding list node + table.
- **Dependencies:** `malloc`, `_et_dynamic_list` global.
- **Integration role:** Older registration path retained for compatibility with generated or external code.
- **Risks:** No lock around `_et_dynamic_list` mutation here (contrast with `add_error_table` path); potential concurrency issues in multithreaded use.
- **Study notes:** Returns `0` on no-op invalid input (`!base || !count || !msgs`) rather than error.

## FILE: `sources/base-system/e2fsprogs/lib/et/internal.h`
- **Purpose:** Small internal shim for legacy `sys_errlist/sys_nerr` declarations when needed.
- **Important symbols/config:** `#ifdef NEED_SYS_ERRLIST` extern declarations; includes `<errno.h>`.
- **Dependencies:** Build-time feature macros.
- **Integration role:** Supports portability branches in error-string resolution.
- **Risks:** Tied to deprecated/non-portable `sys_errlist` interfaces on some platforms.
- **Study notes:** Most modern paths in `error_message.c` prefer `strerror` when available.

