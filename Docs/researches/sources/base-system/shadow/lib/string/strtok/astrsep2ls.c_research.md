# Research: sources/base-system/shadow/lib/string/strtok/astrsep2ls.c

Source group: `group-004460-c848c6bcc5e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/lib/string/strtok/astrsep2ls.c`
- **Purpose:** Out-of-line definition unit for `astrsep2ls()` inline API.
- **Important symbols/configuration:** `extern inline char **astrsep2ls(...)`; includes `config.h` and its own header.
- **Dependencies:** [`astrsep2ls.h`] for implementation body and attributes.
- **Integration role:** Ensures one translation unit can emit/link a symbol for an inline function (toolchain/linkage pattern).
- **Risks:** Inline linkage semantics differ across compilers/flags; this file exists to reduce ODR/link surprises.
- **Study notes:** Check project-wide inline policy (`extern inline` vs `static inline`) when debugging duplicate/missing symbols.

## `sources/base-system/shadow/lib/string/strtok/astrsep2ls.h`
- **Purpose:** Allocate and build a NULL-terminated token list (`char **`) from an input string split by delimiters.
- **Important symbols/configuration:** `astrsep2ls()`, `xastrsep2ls()` macro (exit-on-NULL), `ATTR_*` annotations.
- **Dependencies:** `malloc_T`, `free`, `strchrscnt`, `strsep2ls`, `exit_if_null`, `attr.h`.
- **Integration role:** Higher-level convenience over `strsep2ls`; central helper when callers need dynamic token arrays.
- **Risks:** Mutates input buffer via tokenization; relies on `strchrscnt(s, delim)+2` sizing assumption; potential overflow/negative-cast concerns if count types are extreme; caller owns returned memory.
- **Study notes:** Verify `strchrscnt` semantics (count of split points), and inspect `malloc_T` for overflow hardening.

## `sources/base-system/shadow/lib/string/strtok/stpsep.c`
- **Purpose:** Out-of-line definition unit for `stpsep()` inline API.
- **Important symbols/configuration:** `extern inline char *stpsep(...)`.
- **Dependencies:** [`stpsep.h`] inline body.
- **Integration role:** Provides linkable symbol under project inline strategy.
- **Risks:** Same compiler/linkage sensitivity as other `extern inline` units.
- **Study notes:** Useful checkpoint if unresolved/duplicate `stpsep` symbol appears.

## `sources/base-system/shadow/lib/string/strtok/stpsep.h`
- **Purpose:** Lightweight tokenizer step returning pointer to the *next* token position without external state.
- **Important symbols/configuration:** `stpsep(char *s, const char *delim)`; comment documents contrast with `strsep`/`strtok`.
- **Dependencies:** libc `strsep`, `attr.h`.
- **Integration role:** Primitive building block for iterative parsing where caller manages traversal pointer explicitly.
- **Risks:** Input string is modified by `strsep`; `delim` is a delimiter set (not substring); empty fields are preserved.
- **Study notes:** Function returns updated local pointer after one split; caller must loop manually if consuming all tokens.

## `sources/base-system/shadow/lib/string/strtok/strsep2arr.c`
- **Purpose:** Out-of-line definition unit for `strsep2arr()` inline API.
- **Important symbols/configuration:** `extern inline ssize_t strsep2arr(...)`.
- **Dependencies:** [`strsep2arr.h`], standard type headers.
- **Integration role:** Emits a linkable instance of array-tokenization helper.
- **Risks:** Standard inline linkage caveats.
- **Study notes:** Mostly build/link plumbing, not business logic.

## `sources/base-system/shadow/lib/string/strtok/strsep2arr.h`
- **Purpose:** Split mutable string into fixed-capacity array of token pointers.
- **Important symbols/configuration:** `strsep2arr()`, `strsep2arr_a()` macro (`countof(a)` guard), returns token count or `-1`.
- **Dependencies:** libc `strsep`, `errno` with `E2BIG`, `sizeof.h` (`countof`), `attr.h`.
- **Integration role:** Core bounded tokenizer used by higher-level list helpers.
- **Risks:** Mutates input; if capacity `n` too small, sets `errno=E2BIG` and fails; does not NULL-terminate beyond returned count.
- **Study notes:** Success condition is `s == NULL` after loop (all tokens consumed); this behavior drives wrappers’ error handling.

## `sources/base-system/shadow/lib/string/strtok/strsep2ls.c`
- **Purpose:** Out-of-line definition unit for `strsep2ls()` inline API.
- **Important symbols/configuration:** `extern inline ssize_t strsep2ls(...)`.
- **Dependencies:** [`strsep2ls.h`], standard type headers.
- **Integration role:** Linkable emission counterpart for inline header implementation.
- **Risks:** Same inline linkage caveats.
- **Study notes:** No additional logic beyond symbol emission.

## `sources/base-system/shadow/lib/string/strtok/strsep2ls.h`
- **Purpose:** Tokenize into a list-of-strings layout (`char *ls[]`) with trailing `NULL`.
- **Important symbols/configuration:** `strsep2ls()`, `strsep2ls_a()` macro, wraps `strsep2arr()` then appends terminator.
- **Dependencies:** `strsep2arr`, `errno/E2BIG`, `countof`, `attr.h`.
- **Integration role:** Safer interface for APIs expecting argv-style NULL-terminated pointer lists.
- **Risks:** Requires extra slot for terminator; if `strsep2arr` fills `n` entries, function errors with `E2BIG`; still mutates source buffer.
- **Study notes:** Return value is token count (excluding trailing NULL); caller should pass capacity for `tokens + 1`.

