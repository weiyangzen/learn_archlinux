# Research: sources/base-system/gawk/support/charset.c

Source group: `group-002170-5d358c019269`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/support/charset.c`

**Purpose**
- Implements `charset_t`: construction, mutation, finalization, membership checks, merging/inversion, and UTF-8 first-byte extraction.
- Provides character-class expansion (`alpha`, `digit`, etc.), equivalence/collation handling, and locale-aware fallback logic.

**Important symbols / configuration**
- Core struct: `struct _charset` with mode flags (`is_utf8`, `locale_is_8bit`, `ignore_case`, `no_newlines`) plus mutable buffers (`chars`, `items`) and finalized range metadata.
- Generated Unicode range tables (`digit`, `alpha`, `upper`, `lower`, `punct`, etc.) and class registry `class_data[]`.
- Equivalence machinery:
  - `equiv_table[]` (large canonical+equivalent sets)
  - `ref_table[]` (map variant -> canonical key)
  - `add_equiv_to_set()` resolves via `bsearch`.
- Cache for locale+class expansion: `class_cache[53]` + `find_class_in_cache()`.
- `MAX_CODE_POINT` fixed at `0x10ffff`.
- Conditional locking in `wide_char_range_loop()` under `HAVE_PTHREADS`.

**Dependencies**
- C runtime + locale/wide-char APIs: `ctype.h`, `wctype.h`, `wchar.h`, `locale.h`.
- Optional `pthread.h` for cache synchronization.
- Internal/public API boundary via `charset.h`.

**Integration role**
- Acts as the reusable character-set engine behind regex/character-class handling in gawk support code.
- Supports three behavior modes:
  - 8-bit locale (`isalpha`-family over `0..255`)
  - UTF-8 fast path via precomputed tables
  - non-UTF-8 wide-char locale path via `iswctype` scan + cache
- Finalization (`charset_finalize`) normalizes chars/ranges into sorted, coalesced intervals for fast `bsearch` membership.

**Risks / caveats**
- Data freshness risk: UTF-8 tables are generated from glibc 2.39 / Unicode 14.0; behavior may lag newer Unicode versions.
- Performance risk:
  - `wide_char_range_loop()` may scan all Unicode code points per uncached locale/class.
  - `charset_add_range()` with `ignore_case` iterates every code point in the range.
- Memory growth risk: class cache is append-only for locale+class keys (no eviction/free path shown).
- Thread-safety is conditional: safe cache mutation only when built with pthread support.
- `no_newlines` enforcement happens at query time (`charset_in_set`), not by removing newline from stored ranges.

**Study notes**
- Read flow in this order: `charset_add_*` -> `charset_finalize` -> `charset_in_set`.
- For class behavior differences, compare `add_cclass_to_set()` branches (`locale_is_8bit` vs `is_utf8` vs `iswctype` fallback).
- Equivalence handling is table-driven, not algorithmic Unicode normalization; coverage depends entirely on embedded tables.

---

### `sources/base-system/gawk/support/charset.h`

**Purpose**
- Declares the public interface for charset operations and error codes.
- Provides linkage/visibility behavior via `Static` macro.

**Important symbols / configuration**
- Opaque type: `typedef struct _charset charset_t;`
- Error enum: `CSET_SUCCESS`, `CSET_EBADPTR`, `CSET_EFROZEN`, `CSET_ECOLLATE`, `CSET_ECTYPE`, `CSET_ESPACE`, `CSET_ERANGE`.
- API surface:
  - lifecycle: `charset_create`, `charset_free`, `charset_copy`, `charset_finalize`
  - mutation: `charset_add_char`, `charset_add_range`, `charset_add_equiv`, `charset_add_cclass`, `charset_add_cclass2`, `charset_merge`, `charset_set_no_newlines`, `charset_add_collate`
  - queries/transforms: `charset_in_set`, `charset_invert`, `charset_firstbytes`, `charset_dump`
- `Static` behavior:
  - if `_MINRX_H` defined: `Static` => `static`
  - otherwise: external declarations (empty macro)

**Dependencies**
- Standard headers: `stdio.h`, `stdbool.h`, `stdint.h`.
- C++ compatibility via `extern "C"` guards.

**Integration role**
- Serves as the contract between charset implementation and callers (likely regex/minrx-related support code).
- `Static` macro allows same header to support internal-static embedding and normal external linkage builds.

**Risks / caveats**
- Build/link behavior is sensitive to `_MINRX_H`; wrong define state can cause unexpected linkage visibility.
- API expects callers to honor finalize/frozen semantics and check returned error codes.

**Study notes**
- Track `_MINRX_H` usage in the wider tree to understand whether functions are intended as TU-local or globally linked in each build mode.
- `charset_firstbytes_t` (`bool bytes[256]`) is a compact optimization output; callers likely use it to prefilter UTF-8 lead bytes.

