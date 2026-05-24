# Research: sources/base-system/glibc/locale/bits/types/__locale_t.h

Source group: `group-002365-21ad8d492347`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/locale/bits/types/__locale_t.h`

**Purpose**
- Defines glibc’s internal locale context type: `struct __locale_struct` and pointer alias `__locale_t`.
- Implements POSIX locale context support while exposing selected internals for performance-sensitive paths (notably ctype operations).

**Important symbols / configuration**
- `struct __locale_struct`
  - `__locales[13]`: per-category locale data pointers (`13 = __LC_LAST`); comment explicitly says `LC_ALL` is **not** a valid index.
  - Fast-path ctype tables:
    - `__ctype_b`
    - `__ctype_tolower`
    - `__ctype_toupper`
  - `__names[13]`: category names; same indexing caveat (`LC_ALL` invalid).
- `typedef struct __locale_struct *__locale_t;`

**Dependencies**
- Relies on forward-declared `struct __locale_data` (defined elsewhere in glibc locale internals).
- Category count/index contract depends on glibc locale constants (`__LC_LAST`, `LC_*` semantics).

**Integration role**
- Core internal representation used behind public `locale_t`.
- Bridges high-level locale APIs (`newlocale`, `uselocale`, `freelocale`, `*_l` functions) to per-category data and ctype lookup tables.

**Risks / gotchas**
- Hard-coded array size (`13`) must stay aligned with `__LC_LAST`; mismatch would break indexing assumptions.
- `LC_ALL` misuse as index is a correctness hazard (explicitly warned in comments).
- Struct layout is internal ABI-sensitive; external code should treat locale objects as opaque.

**Study notes**
- Good file to map locale category indexing and ctype acceleration strategy.
- Follow-up: inspect where `__locale_struct` is allocated/populated and how `__ctype_*` pointers are updated during locale switches.

---

### `sources/base-system/glibc/locale/bits/types/locale_t.h`

**Purpose**
- Defines public-facing type alias `locale_t` by including internal `__locale_t`.

**Important symbols / configuration**
- `typedef __locale_t locale_t;`
- Include guard `_BITS_TYPES_LOCALE_T_H`.
- Includes `<bits/types/__locale_t.h>`.

**Dependencies**
- Directly depends on internal type definition header.
- No additional data structures or logic.

**Integration role**
- Thin type-export shim from glibc internals to public headers.
- Ensures consistent `locale_t` identity across libc interfaces.

**Risks / gotchas**
- Any internal representation change in `__locale_t` propagates here; compatibility discipline is required upstream.
- Minimal file, but critical in header layering and API type consistency.

**Study notes**
- This file is mostly a linkage point; substantive behavior is in `__locale_t` definition and locale API implementation files.

