# Research: sources/base-system/openssh-portable/openbsd-compat/timingsafe_bcmp.c

Source group: `group-004286-b00fe023a9b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `strsep.c`
- **Purpose:** Portable fallback for `strsep(3)` when platform libc lacks it (`#if !defined(HAVE_STRSEP)`), enabling tokenization on delimiter sets with empty-token support.
- **Important symbols/config:** `strsep(char **stringp, const char *delim)` mutates input buffer in place, writes `'\0'` at delimiter, advances `*stringp`, returns `NULL` when exhausted.
- **Dependencies:** `includes.h`, `<string.h>`, `<stdio.h>` (stdio appears unused in this file).
- **Integration role:** Part of OpenSSH `openbsd-compat` shims so higher-level code can call `strsep` uniformly across OSes.
- **Risks:** In-place mutation requires writable buffers; passing string literals is unsafe. Behavior differs from `strtok` (preserves empty fields), so callers must expect that.
- **Study notes:** Note the inner `do/while` delimiter scan and the `c==0` path that sets `s=NULL` to signal completion.

### `strtoll.c`
- **Purpose:** Fallback implementation of `strtoll(3)` for systems without `HAVE_STRTOLL`.
- **Important symbols/config:** Handles base autodetection (`0`, `0x`), sign, whitespace, overflow via `cutoff/cutlim`, sets `errno=ERANGE`, writes `endptr`.
- **Dependencies:** `includes.h`, `<ctype.h>`, `<errno.h>`, `<limits.h>`, `<stdlib.h>`, `<sys/types.h>`.
- **Integration role:** Provides consistent numeric parsing semantics used by portable code and by `strtonum` fallback.
- **Risks:** No locale-specific digit handling (intentional). If `base` is invalid (e.g. 1 or >36), behavior relies on algorithm path rather than explicit validation.
- **Study notes:** Negative accumulation path (`acc -= c`) avoids overflow asymmetry around `LLONG_MIN`.

### `strtonum.c`
- **Purpose:** Safe decimal-to-`long long` parser with range checks and human-readable error strings, for platforms lacking `strtonum`.
- **Important symbols/config:** Error classes `INVALID/TOOSMALL/TOOLARGE`; API `strtonum(..., minval, maxval, errstrp)`; always base-10 via `strtoll(...,10)`.
- **Dependencies:** `includes.h`, `<stdlib.h>`, `<limits.h>`, `<errno.h>`, and `strtoll` availability (native or fallback).
- **Integration role:** Preferred strict integer parsing helper in OpenBSD-style code paths; simplifies caller error handling.
- **Risks:** Returns `0` on any error, so callers must check `errstrp`/`errno` (not return value alone). Temporarily resets `errno`.
- **Study notes:** `ev[0].err = errno` preserves incoming errno when parse succeeds.

### `strtoul.c`
- **Purpose:** Portable fallback for `strtoul(3)` when `HAVE_STRTOUL` is absent.
- **Important symbols/config:** Parses optional sign, base prefixes, computes overflow thresholds with `ULONG_MAX`; on overflow sets `errno=ERANGE`, returns `ULONG_MAX`.
- **Dependencies:** `includes.h`, `<ctype.h>`, `<errno.h>`, `<limits.h>`, `<stdlib.h>`.
- **Integration role:** Compatibility layer for unsigned numeric parsing across libc variants.
- **Risks:** Accepts leading `-` and applies unary negation in unsigned domain (`acc = -acc`), which is standard-but-surprising to many callers.
- **Study notes:** End-pointer logic mirrors BSD behavior: if no digits consumed, `*endptr = nptr`.

### `strtoull.c`
- **Purpose:** Fallback `strtoull(3)` implementation under `#ifndef HAVE_STRTOULL`.
- **Important symbols/config:** Same parser pattern as `strtoul`, but with `unsigned long long`, `ULLONG_MAX`, and 64-bit range handling.
- **Dependencies:** `includes.h`, `<sys/types.h>`, `<ctype.h>`, `<errno.h>`, `<limits.h>`, `<stdlib.h>`.
- **Integration role:** Ensures 64-bit unsigned conversions are available for portable OpenSSH code.
- **Risks:** Same signed-minus behavior in unsigned result space; callers must handle `ERANGE` and `endptr` correctly.
- **Study notes:** Overflow detection condition includes explicit parentheses, reducing precedence ambiguity vs older C idioms.

### `sys-queue.h`
- **Purpose:** Bundled BSD queue/list macro framework for platforms with missing/broken `<sys/queue.h>`.
- **Important symbols/config:** Undefines many possibly-preexisting macros, then redefines families: `SLIST`, `LIST`, `SIMPLEQ`, `XSIMPLEQ`, `TAILQ`; optional debug poisoning via `QUEUE_MACRO_DEBUG` or kernel diagnostic flags (`_Q_INVALIDATE`).
- **Dependencies:** Macro-only header; `XSIMPLEQ_INIT` requires `arc4random_buf` availability in including build context.
- **Integration role:** Foundational intrusive container API used by many OpenSSH/OpenBSD-origin structures without per-platform rewrites.
- **Risks:** Macro side effects and multiple-evaluation hazards if arguments have side effects; intrusive design demands strict field/type consistency; no thread safety.
- **Study notes:** `XSIMPLEQ` adds pointer obfuscation via XOR cookie (hardening/tamper-detection flavor), unlike standard BSD queue headers on many systems.

### `sys-tree.h`
- **Purpose:** Portable OpenBSD-style balanced tree macro library: splay trees and red-black trees.
- **Important symbols/config:** `SPLAY_*` and `RB_*` head/entry/access macros; `SPLAY_GENERATE` and `RB_GENERATE(_STATIC)` emit full functions from a comparator; `RB_AUGMENT` hook for subtree metadata maintenance; compatibility tweak for `NO_ATTRIBUTE_ON_RETURN_TYPE`.
- **Dependencies:** Includes `config.h`; otherwise macro-generated C using caller-provided struct/comparator definitions.
- **Integration role:** Enables high-performance ordered maps/sets in portable code without relying on nonstandard libc headers.
- **Risks:** Heavy macro metaprogramming can obscure diagnostics; comparator correctness is critical (must define strict weak ordering); misuse can corrupt tree invariants silently.
- **Study notes:** `RB_NFIND` (lower-bound style) and safe iteration macros are particularly useful for mutation during traversal.

### `timingsafe_bcmp.c`
- **Purpose:** Constant-time-ish byte-compare fallback when `HAVE_TIMINGSAFE_BCMP` is absent.
- **Important symbols/config:** `timingsafe_bcmp(const void *b1, const void *b2, size_t n)` XOR-accumulates all bytes and returns `0` for equal, nonzero for different (`ret != 0`).
- **Dependencies:** `includes.h` for `size_t` and declarations.
- **Integration role:** Used in security-sensitive comparisons (keys, MACs, secrets) to reduce timing leakage vs early-exit `memcmp`.
- **Risks:** Compiler optimizations can theoretically affect timing guarantees; still much safer than naive compare. Requires fixed-length inputs at call sites.
- **Study notes:** Return semantics match `bcmp`-style equal/non-equal, not lexicographic ordering.

### `vis.c`
- **Purpose:** Fallback implementation of `vis`/`strvis`/`strnvis` (and disabled `stravis`/`strvisx`) when `strnvis` is missing or broken.
- **Important symbols/config:** `isvisible` macro controls pass-through vs escaping; supports flags like `VIS_CSTYLE`, `VIS_OCTAL`, `VIS_GLOB`, `VIS_NOSLASH`, `VIS_DQ`, `VIS_SAFE`, `VIS_ALL`; exports weak aliases via `DEF_WEAK`.
- **Dependencies:** `includes.h`, system C headers, local `"vis.h"`.
- **Integration role:** Encodes bytes into printable/safe textual form for logs, diagnostics, and contexts needing escaped control characters.
- **Risks:** Buffer sizing is caller-sensitive (`strvis` needs up to ~4x expansion); `strnvis` truncation semantics require callers to inspect returned required length.
- **Study notes:** `strnvis` computes full encoded length even after truncation by continuing virtual counting with `tbuf`.

### `vis.h`
- **Purpose:** Compatibility header declaring vis/unvis APIs and encoding flags when system support is absent/broken.
- **Important symbols/config:** Flag bitmasks (`VIS_*`), unvis result codes (`UNVIS_*`), prototypes for `vis`, `strvis`, `strnvis`, `strunvis`, `strnunvis`, etc., with bounded-string attributes.
- **Dependencies:** `includes.h`, `<sys/types.h>`, `<limits.h>`.
- **Integration role:** Shared contract for `vis.c` fallback and any callers expecting OpenBSD vis/unvis interfaces.
- **Risks:** Declares APIs (`strunvis`, `unvis`, `strnunvis`) not implemented in shown `vis.c` chunk; implementation likely elsewhere and must stay ABI-compatible.
- **Study notes:** Guard condition mirrors `vis.c`: active only under `!HAVE_STRNVIS || BROKEN_STRNVIS`.

### `xcrypt.c`
- **Purpose:** Portable wrapper around password hashing and shadow password retrieval across diverse Unix variants.
- **Important symbols/config:** `xcrypt(password, salt)` picks runtime backend (`crypt`/`bigcrypt`/`DES_crypt` alias); `pick_salt()` derives algorithm prefix from existing account hashes; `shadow_pw(struct passwd *)` abstracts shadow/adjunct sources under multiple feature macros.
- **Dependencies:** `includes.h`; libc account APIs (`getpwent`, `getspnam`, etc.); many platform feature macros (`HAVE_SHADOW_H`, `HAVE_SECUREWARE`, `__hpux`, `USE_LIBIAF`, `WITH_OPENSSL`, etc.).
- **Integration role:** Centralizes authentication-hash portability so auth code can call one interface despite OS-specific password DB layouts.
- **Risks:** Reads system account databases (privilege/availability dependent); hash backend security depends on host `crypt` policy; fallback salt `"xx"` implies legacy DES style when no modern salt found.
- **Study notes:** `pick_salt` caches salt statically and scrubs retrieved password buffer with `explicit_bzero` after parsing prefix.

