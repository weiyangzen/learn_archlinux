# Research: sources/base-system/glibc/wctype/bits/wctype-wchar.h

Source group: `group-003284-1bdda4c1063e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/wctype/bits/wctype-wchar.h`

**Purpose**
- Internal glibc header that supplies wide-character classification/case-mapping types, bit masks, and function declarations used by `<wctype.h>` / `<wchar.h>`.
- Bridges standards differences: C99 expects these in `<wctype.h>`, Unix98 in `<wchar.h>`.

**Important symbols / configuration**
- Include guard: `_BITS_WCTYPE_WCHAR_H`.
- Direct-include protection: errors unless `_WCTYPE_H` or `_WCHAR_H` is already defined.
- Type alias: `typedef unsigned long int wctype_t;` (descriptor for locale-specific character classes).
- Bit machinery:
  - `_ISwbit(bit)` macro depends on `__BYTE_ORDER` from `<bits/endian.h>`.
  - Handles stored classification flags in network byte order (big-endian), including conversion logic for little-endian machines.
- Classification enum constants:
  - Indexes: `__ISwupper`, `__ISwlower`, ... `__ISwalnum`.
  - Bitmask values: `_ISwupper`, `_ISwlower`, ... `_ISwalnum`.
- API declarations (extern, `__THROW`), including:
  - Classification: `iswalnum`, `iswalpha`, `iswcntrl`, `iswdigit`, `iswgraph`, `iswlower`, `iswprint`, `iswpunct`, `iswspace`, `iswupper`, `iswxdigit`, and `iswblank` under `__USE_ISOC99`.
  - Extensible classification: `wctype`, `iswctype`.
  - Case mapping: `towlower`, `towupper`.

**Dependencies**
- `<bits/types.h>`, `<bits/types/wint_t.h>` for core internal types.
- `<bits/endian.h>` when `_ISwbit` needs definition.
- Uses glibc internal macros from surrounding headers: `__BEGIN_DECLS`, `__END_DECLS`, `__THROW`, feature-test macros like `__USE_ISOC99`.

**Integration role**
- Acts as ABI-visible declaration layer for wide-char classification in libc headers while keeping endian-sensitive bit encoding consistent with locale data representation.
- Provides shared symbolic class bit definitions likely consumed by classification internals and related headers.

**Risks / gotchas**
- Internal header: including it directly is unsupported and intentionally blocked.
- Endianness logic is subtle; changing `_ISwbit` or enum ordering can break compatibility with classification tables.
- `wctype_t` width and enum mask assumptions are ABI-sensitive.
- `iswblank` availability is feature-macro gated (`__USE_ISOC99`), so callers must account for conditional declaration.

**Study notes**
- Compare this header with implementations of `isw*`/`tow*` to trace how these bitmasks map to locale tables at runtime.
- Verify how `_ISw*` constants align with locale data generation files to understand why network byte order is enforced.
- Review feature-test macro paths (`_GNU_SOURCE`, C99 toggles) to see which declarations surface under different compilation modes.

