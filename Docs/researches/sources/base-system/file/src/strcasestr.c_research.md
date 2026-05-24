# Research: sources/base-system/file/src/strcasestr.c

Source group: `group-002069-0e551c92faaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/file/src/softmagic.c`
- **Purpose:** Core libmagic matcher/renderer: walks compiled magic entries, evaluates tests (including continuations/indirect/use), and prints annotations/description output.
- **Important symbols/config:** `file_softmagic`, `match`, `mget`, `mconvert`, `magiccheck`, `mprint`, `moffset`, `msetoffset`; endian macros (`BE16/32/64`, `LE*`, `ME32`); arithmetic/mask macros (`DO_CVT*`, `CHECKOVFL`); recursion guards `indir_max`/`name_max`; behavior flags like `MAGIC_CONTINUE`, `MAGIC_NODESC`, `MAGIC_MIME_TYPE`, `MAGIC_APPLE`, `MAGIC_EXTENSION`, `MAGIC_DEBUG`.
- **Dependencies:** `file.h`, `magic.h`, `der.h`; regex wrappers (`file_regcomp/exec/free`), buffer helpers (`buffer_fill/init/fini`, push/pop buffers), formatting/output helpers (`file_printf`, `file_separator`, `fmtcheck`), DER helpers (`der_cmp`, `der_offs`).
- **Integration role:** Central execution engine between parsed magic database (`ms->mlist`) and final file-type output; also handles nested rule execution (`FILE_INDIRECT`, `FILE_USE`) and output formatting policy.
- **Risks:** Very high control-flow complexity (continuation levels + flush paths); many integer casts/offset computations (`size_t`/`uint32_t`/`intmax_t`) create edge-case risk on very large inputs; regex/search path mutates shared search state; formatting safety is defensive but spread across `check_fmt` + `fmtcheck`; behavior is highly flag-dependent and easy to regress.
- **Study notes:** Read in order: `file_softmagic` → `match` continuation model → `mget` data extraction/indirection → `mconvert`/`magiccheck` compare semantics → `mprint` output. Track `ms->offset`, `ms->eoffset`, `ms->c.li[cont_level]` as the primary state.

## `sources/base-system/file/src/strcasestr.c`
- **Purpose:** Local fallback implementation of case-insensitive substring search.
- **Important symbols/config:** `_strncasecmp` helper and exported `strcasestr`.
- **Dependencies:** `file.h`, `<ctype.h>`, `<string.h>`, `<assert.h>`.
- **Integration role:** Portability shim used when platform libc lacks `strcasestr`.
- **Risks:** Case folding uses `tolower` (C locale semantics, not Unicode-aware); returns non-const pointer via cast from const input.
- **Study notes:** Simple linear scan + bounded case-insensitive compare; behavior mirrors classic BSD implementation.

## `sources/base-system/file/src/strlcat.c`
- **Purpose:** OpenBSD-compatible `strlcat` fallback.
- **Important symbols/config:** `strlcat(dst, src, siz)` with truncation-detecting return contract.
- **Dependencies:** `file.h`, `<sys/types.h>`, `<string.h>`.
- **Integration role:** Safe string concatenation primitive for portability.
- **Risks:** Assumes `src` is NUL-terminated; if `dst` is not NUL-terminated within `siz`, function avoids overflow but returns size signaling truncation.
- **Study notes:** Return value is intended length (`strlen(src)+min(siz, initial strlen(dst))`) and must be checked by callers.

## `sources/base-system/file/src/strlcpy.c`
- **Purpose:** OpenBSD-compatible `strlcpy` fallback.
- **Important symbols/config:** `strlcpy(dst, src, siz)` always NUL-terminates when `siz>0`, returns full source length.
- **Dependencies:** `file.h`, `<sys/types.h>`, `<string.h>`.
- **Integration role:** Safe copy primitive for portable bounded string handling.
- **Risks:** Caller must interpret `retval >= siz` as truncation; still requires valid `src`.
- **Study notes:** Implementation is canonical and minimal; good baseline utility for older libc targets.

## `sources/base-system/file/src/swap.c`
- **Purpose:** Manual byte-swap implementations when system `bswap` headers are unavailable.
- **Important symbols/config:** `file_swap2`, `file_swap4`, `file_swap8`; compiled only if neither `HAVE_BYTESWAP_H` nor `HAVE_SYS_BSWAP_H` is set.
- **Dependencies:** `file.h`, `swap.h`.
- **Integration role:** Endianness utility backing magic parsing/serialization paths needing fixed byte-order conversions.
- **Risks:** Low algorithmic risk; conditional compilation must stay consistent with `swap.h` macro selection.
- **Study notes:** Uses byte-pointer rewrites of local temporaries; straightforward and portable C.

## `sources/base-system/file/src/swap.h`
- **Purpose:** Endianness abstraction layer selecting platform `bswap_*` macros or local fallback prototypes.
- **Important symbols/config:** Feature gates `HAVE_BYTESWAP_H`, `HAVE_SYS_BSWAP_H`; API surface `file_swap2/4/8`.
- **Dependencies:** `<byteswap.h>` and/or `<sys/bswap.h>` when available.
- **Integration role:** Single include point for swap operations across source tree.
- **Risks:** Build-system feature detection errors can misroute to wrong implementation path.
- **Study notes:** Header-level macro mapping keeps call sites uniform regardless of platform.

## `sources/base-system/file/src/tar.h`
- **Purpose:** Defines TAR header layout/constants used by TAR-related detection/parsing.
- **Important symbols/config:** `RECORDSIZE` (512), name/user/group sizes, `union record` with `struct header`, `TMAGIC`, `GNUTMAGIC`.
- **Dependencies:** None beyond C layout rules.
- **Integration role:** Shared binary-structure contract for reading TAR headers.
- **Risks:** On-disk format assumptions are strict; consumers must treat fields as fixed-width ASCII/octal text and avoid host-endianness assumptions.
- **Study notes:** This file is schema-only; behavior lives in TAR parsing code elsewhere.

## `sources/base-system/file/src/vasprintf.c`
- **Purpose:** Portable `vasprintf` implementation with internal format parsing and dynamic output buffer growth.
- **Important symbols/config:** `xprintf_struct`; `realloc_buff`, `usual_char`, `dispatch`, `print_it`, `type_s`, `core`, `vasprintf`; allocation constants `ALLOC_CHUNK`, `ALLOC_SECURITY_MARGIN`; `va_copy`/`__va_copy` fallbacks.
- **Dependencies:** `file.h`, stdarg/ctype/string/stdlib/limits/assert; relies on libc `vsprintf`.
- **Integration role:** Supplies missing libc API; likely used by higher-level formatting/logging paths expecting GNU-style `vasprintf`.
- **Risks:** Uses `vsprintf` (not `vsnprintf`) with heuristic pre-allocation plus sentinel/assert overflow detection; if assertions are disabled, overflow detection weakens. Format support is partial and hand-parsed; `%n` is supported and writes through caller pointer; behavior for malformed formats is nonstandard by design.
- **Study notes:** Two-length model (`real_len` vs `pseudo_len`) is key: produced buffer may truncate internally during computation but returned length tracks virtual full output. Potential audit target for memory-safety hardening.

