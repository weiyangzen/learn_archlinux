# Research: sources/base-system/shadow/lib/string/strcmp/strcaseprefix.h

Source group: `group-004456-aacb41f83b71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/string/strcmp/strcaseeq.c`
- **Purpose:** TU stub that pulls in `strcaseeq.h`; no standalone logic.
- **Important symbols/config:** Includes `config.h` and header only.
- **Dependencies:** Build/config system and header macro definition.
- **Integration role:** Ensures the `strcaseeq` facility is represented in library compilation units.
- **Risks:** No runtime risk here; behavior is entirely in header macro.
- **Study notes:** Pattern matches other tiny `.c` wrappers in this directory.

### `sources/base-system/shadow/lib/string/strcmp/strcaseeq.h`
- **Purpose:** Defines case-insensitive string equality helper.
- **Important symbols/config:** `#define strcaseeq(s1, s2) (!strcasecmp(s1, s2))`.
- **Dependencies:** `<strings.h>` for `strcasecmp`; `config.h`.
- **Integration role:** Lightweight call-site readability wrapper around libc compare.
- **Risks:** Assumes both inputs are valid NUL-terminated strings; macro has no type safety beyond libc signature.
- **Study notes:** Pure macro API (no inline function), unlike prefix helpers.

### `sources/base-system/shadow/lib/string/strcmp/strcaseprefix.c`
- **Purpose:** Emits external inline definition linkage for `strcaseprefix_`.
- **Important symbols/config:** `extern inline const char *strcaseprefix_(...)`.
- **Dependencies:** `strcaseprefix.h` inline body; compiler inline semantics.
- **Integration role:** Supports reusable inline utility without multiple-definition issues across TUs.
- **Risks:** Depends on project’s expected C inline model; portability can be sensitive if compiler modes differ.
- **Study notes:** Same pattern used by `strprefix.c` and `strneq.c`.

### `sources/base-system/shadow/lib/string/strcmp/strcaseprefix.h`
- **Purpose:** Case-insensitive prefix check returning pointer past matched prefix.
- **Important symbols/config:** `strcaseprefix` macro with `_Generic` const-preserving return type; `strcaseprefix_` inline uses `strncasecmp` + `strlen(prefix)`.
- **Dependencies:** `<string.h>`, `attr.h`, `cast.h`, `config.h`.
- **Integration role:** Lets callers both test prefix and consume remainder (`s + strlen(prefix)`).
- **Risks:** `strlen(prefix)` computed twice; expects NUL-terminated `s`/`prefix`; GNU statement-expression and `_Generic` reduce strict portability.
- **Study notes:** Return-`NULL`/return-tail contract mirrors `strprefix_` exactly, only compare mode differs.

### `sources/base-system/shadow/lib/string/strcmp/streq.c`
- **Purpose:** TU stub for `streq.h`; no logic.
- **Important symbols/config:** Includes `config.h` and `streq.h`.
- **Dependencies:** Header macro implementation.
- **Integration role:** Keeps module structure consistent with other string helpers.
- **Risks:** None in this file itself.
- **Study notes:** Same minimal pattern as `strcaseeq.c`.

### `sources/base-system/shadow/lib/string/strcmp/streq.h`
- **Purpose:** Defines case-sensitive string equality helper.
- **Important symbols/config:** `#define streq(s1, s2) (!strcmp(s1, s2))`.
- **Dependencies:** `<string.h>` for `strcmp`; `config.h`.
- **Integration role:** Readability wrapper used throughout codebase.
- **Risks:** Inputs must be proper strings; macro form offers no extra safeguards.
- **Study notes:** Sibling to `strcaseeq` with only comparator swapped.

### `sources/base-system/shadow/lib/string/strcmp/strneq.c`
- **Purpose:** Emits external inline symbol for `strneq`.
- **Important symbols/config:** `extern inline bool strneq(...)`.
- **Dependencies:** `strneq.h`, `<stdbool.h>`, `<stddef.h>`.
- **Integration role:** Provides linkable definition strategy for inline function.
- **Risks:** Same inline-model portability considerations as other `extern inline` files.
- **Study notes:** Works with header’s `ATTR_NONSTRING`-annotated API.

### `sources/base-system/shadow/lib/string/strcmp/strneq.h`
- **Purpose:** Compare a fixed-size nonstring buffer against a C string.
- **Important symbols/config:** `strneq_a(strn, s)` uses `countof(strn)`; `strneq` inline checks `strlen(s) > size` then `strncmp(strn, s, size) == 0`.
- **Dependencies:** `<string.h>`, `<stdbool.h>`, `attr.h`, `sizeof.h`.
- **Integration role:** Bridges array/nonstring data with string literals or parsed strings.
- **Risks:** Semantics are strict: comparison over full `size` means bytes after `s`’s NUL in `strn` can force mismatch; callers must understand padding/termination expectations.
- **Study notes:** `ATTR_NONSTRING` documents intent to accept buffers not guaranteed to be NUL-terminated.

### `sources/base-system/shadow/lib/string/strcmp/strprefix.c`
- **Purpose:** Emits external inline linkage for `strprefix_`.
- **Important symbols/config:** `extern inline const char *strprefix_(...)`.
- **Dependencies:** `strprefix.h` inline definition.
- **Integration role:** Library-level support for prefix helper across translation units.
- **Risks:** Inline linkage behavior depends on compiler/C standard mode.
- **Study notes:** Structural twin of `strcaseprefix.c`.

### `sources/base-system/shadow/lib/string/strcmp/strprefix.h`
- **Purpose:** Case-sensitive prefix check returning pointer after prefix on match.
- **Important symbols/config:** `strprefix` macro with `_Generic` return-const adaptation; inline `strprefix_` uses `strncmp(s, prefix, strlen(prefix))`.
- **Dependencies:** `<string.h>`, `<stddef.h>`, `attr.h`, `cast.h`, `config.h`.
- **Integration role:** Common parse helper for “match prefix then continue scanning”.
- **Risks:** `strlen(prefix)` recalculated; requires valid NUL-terminated inputs; uses GNU statement expression and `_Generic`.
- **Study notes:** API contract is explicitly documented in comments and reused by case-insensitive variant.

