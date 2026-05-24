# Research: sources/base-system/usbutils/ccan/str/str_debug.h

Source group: `group-009216-1099a22b7a3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/usbutils/ccan/str/str.h`

**Purpose**
- Core CCAN string helper header: readability macros (`streq`, `strstarts`), suffix check (`strends`), numeric buffer sizing (`STR_MAX_CHARS`), safe `ctype` wrappers (`cis*`), and optional debug-time misuse traps.
- Provides API surface plus inline utilities; implementation for some symbols (e.g., `strcount`) is elsewhere.

**Important symbols/configuration**
- `streq(a,b)`: `strcmp(...) == 0` convenience macro.
- `strstarts(str,prefix)`: prefix check via `strncmp` + `strlen(prefix)`.
- `strends(const char *str, const char *postfix)`: inline suffix check.
- `stringify(expr)` / `stringify_1(expr)`: macro-to-string with expansion indirection.
- `size_t strcount(const char *haystack, const char *needle);`: counts non-overlapping substring occurrences.
- `STR_MAX_CHARS(type_or_expr)`: compile-time upper bound for decimal/hex/signed textual representation; includes type-check side channel via `STR_MAX_CHARS_TCHECK_` when `HAVE_TYPEOF`.
- `cis*` wrappers (`cisalnum`, `cisalpha`, etc.): cast to `unsigned char` before calling `<ctype.h>` routines to avoid signed-char UB pitfalls.
- Debug gate: `#ifdef CCAN_STR_DEBUG` rewires `isalnum`/`strstr`/`strchr`/`strrchr` to checked wrappers and type-aware replacements.
- Feature macros influence behavior: `HAVE_TYPEOF`, `HAVE_ISBLANK`, `HAVE_BUILTIN_TYPES_COMPATIBLE_P`.

**Dependencies**
- Local: `../config.h`, `../str/str_debug.h`, and under debug `ccan/build_assert/build_assert.h`.
- Standard: `<string.h>`, `<stdbool.h>`, `<limits.h>`, `<ctype.h>`.

**Integration role**
- Shared low-level utility layer used by higher usbutils/ccan code for safer string/character handling and more readable comparisons.
- Debug mode provides defensive compile-time/runtime checks without affecting release builds unless `CCAN_STR_DEBUG` is enabled.

**Risks**
- Macro arguments may be evaluated multiple times (`strstarts`, `streq`), so side-effect expressions are unsafe.
- `strends` calls `strlen` repeatedly; inefficient on long strings in hot paths.
- Debug macro redefinitions (`isalnum`, `strstr`, etc.) can surprise external code if include order or expectations differ.
- `strcount` behavior for empty `needle` is not documented here; caller assumptions may diverge from implementation.

**Study notes**
- Verify actual `strcount` implementation semantics (especially empty substring handling).
- Check build config values in `config.h` to know which debug/type-safety paths are active.
- If debugging weird ctype/string behavior, confirm whether `CCAN_STR_DEBUG` was compiled in.

## FILE: `sources/base-system/usbutils/ccan/str/str_debug.h`

**Purpose**
- Declares debug-wrapper functions used when `CCAN_STR_DEBUG` is enabled in `str.h`.
- Supports macro hijacking of standard `ctype` and selected string search APIs.

**Important symbols/configuration**
- Conditional declarations under `#ifdef CCAN_STR_DEBUG`:
- `str_is*` family (`str_isalnum`, `str_isalpha`, ... `str_isxdigit`, optionally `str_isblank`).
- String search wrappers: `str_strstr`, `str_strchr`, `str_strrchr`.
- Optional local toggle comment: `/* #define CCAN_STR_DEBUG 1 */`.

**Dependencies**
- Relies on compile-time feature macro `HAVE_ISBLANK` (expected from shared config path).
- Included by `str.h`; not standalone functional without corresponding `.c` implementations.

**Integration role**
- Companion header for debug instrumentation path in `str.h`.
- Enables safer diagnostics by routing calls through wrappers once standard names are macro-redefined.

**Risks**
- If `CCAN_STR_DEBUG` is enabled but wrapper implementations are missing from the build, link failures occur.
- Signature compatibility with macro-substituted standard functions must remain exact to avoid subtle type issues.

**Study notes**
- Locate the implementation unit defining `str_is*` and `str_str*` to confirm runtime checks and error behavior.
- Confirm whether project build ever enables `CCAN_STR_DEBUG`; many deployments leave it off.

