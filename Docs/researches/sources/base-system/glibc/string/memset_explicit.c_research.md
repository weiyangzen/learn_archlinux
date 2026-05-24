# Research: sources/base-system/glibc/string/memset_explicit.c

Source group: `group-002606-eec181432f12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/string/Depend`
- **Purpose & role:** Declares subdir-level build dependency on `localedata`, ensuring locale data is ready for locale-sensitive string tests/functions.
- **Key config/deps:** Single token `localedata`.
- **Risks & study notes:** Easy to overlook; if locale generation order changes, collation/error-message tests can fail nondeterministically.

### `sources/base-system/glibc/string/Makefile`
- **Purpose & role:** Central build/test manifest for glibc `string/` subdir (headers, routines, test sets, locale-dependent tests, compiler/link flags).
- **Key symbols/config/deps:** `routines`, `tests`, `xtests`, `tests-translation`, `routines_no_fortify`, `LOCALES`, per-file `CFLAGS-*`, `LDFLAGS-*`, `include ../Rules`, `include ../gen-locales.mk`.
- **Risks & study notes:** High coupling to test infra and locale tooling (`MSGFMT`, `run-built-tests`, shared/static mode). Important for ABI/test coverage mapping and for understanding why some routines disable stack protector or fortify.

### `sources/base-system/glibc/string/Versions`
- **Purpose & role:** ELF symbol version script for `libc` string-related exports across GLIBC versions.
- **Key symbols/config/deps:** Version blocks (`GLIBC_2.0`…`GLIBC_2.43`), legacy/internal entry points (`__argz_*`, `__memcmpeq`, etc.), newly added APIs (`strlcpy/strlcat`, `memset_explicit`).
- **Risks & study notes:** ABI-critical; edits can break binary compatibility. Use alongside `string-inlines.c` compat symbols and `Makefile` routine list.

### `sources/base-system/glibc/string/_strerror.c`
- **Purpose & role:** GNU `strerror_r`-style implementation returning translated error text or formatted `"Unknown error N"`.
- **Key symbols/config/deps:** `__strerror_r`, `__get_errlist`, `_()` i18n, `__snprintf`, `weak_alias(strerror_r)`.
- **Risks & study notes:** Buffer sizing/error path sensitivity; translation dependency means locale state affects output.

### `sources/base-system/glibc/string/argz-addsep.c`
- **Purpose & role:** Appends delimiter-separated text into argz vector, normalizing delimiters to `'\0'`.
- **Key symbols/config/deps:** `__argz_add_sep`, `realloc`, delimiter collapsing logic.
- **Risks & study notes:** In-place length adjustment (`nlen--`) is subtle; malformed delimiter edge cases worth fuzzing.

### `sources/base-system/glibc/string/argz-append.c`
- **Purpose & role:** Core argz append primitive and `argz_add` wrapper.
- **Key symbols/config/deps:** `__argz_append`, `__argz_add`, `realloc`, `memcpy`, `strlen`.
- **Risks & study notes:** Straightforward ENOMEM handling; central dependency for other argz/envz operations.

### `sources/base-system/glibc/string/argz-count.c`
- **Purpose & role:** Counts number of entries in argz blob.
- **Key symbols/config/deps:** `__argz_count`, iterative `strlen` stepping.
- **Risks & study notes:** Assumes well-formed `len`/NUL layout; corrupted blobs can overrun logical assumptions.

### `sources/base-system/glibc/string/argz-create.c`
- **Purpose & role:** Builds argz from `argv[]`.
- **Key symbols/config/deps:** `__argz_create`, total-length pass, `malloc`, `__stpcpy`.
- **Risks & study notes:** `argv` must be NULL-terminated; no partial rollback complexity because single allocation.

### `sources/base-system/glibc/string/argz-ctsep.c`
- **Purpose & role:** Creates argz from delimiter-separated string.
- **Key symbols/config/deps:** `__argz_create_sep`, delimiter compaction, `malloc/free`.
- **Risks & study notes:** Empty/adjacent delimiters shrink length; subtle `nlen` bookkeeping path when result becomes empty.

### `sources/base-system/glibc/string/argz-delete.c`
- **Purpose & role:** Removes one argz entry in place.
- **Key symbols/config/deps:** `argz_delete`, `memmove`, `free` on empty result.
- **Risks & study notes:** Caller must pass valid `entry` pointer within blob; no explicit bounds validation.

### `sources/base-system/glibc/string/argz-extract.c`
- **Purpose & role:** Converts argz blob into `argv` pointer array.
- **Key symbols/config/deps:** `__argz_extract`, `strlen` scanning.
- **Risks & study notes:** Requires caller-provided `argv` capacity (`argz_count+1`); no internal bounds checks.

### `sources/base-system/glibc/string/argz-insert.c`
- **Purpose & role:** Inserts new entry before a chosen argz position.
- **Key symbols/config/deps:** `__argz_insert`, pointer validation, `realloc`, `memmove`.
- **Risks & study notes:** `before` normalization to entry start is subtle; invalid pointers return `EINVAL`.

### `sources/base-system/glibc/string/argz-next.c`
- **Purpose & role:** Iterator helper for argz traversal.
- **Key symbols/config/deps:** `__argz_next`, `strchr`, hidden/static weak aliases.
- **Risks & study notes:** Depends on consistent `argz_len`; common building block for replacement/merge logic.

### `sources/base-system/glibc/string/argz-replace.c`
- **Purpose & role:** Replaces substring occurrences in each argz entry, rebuilding buffer if needed.
- **Key symbols/config/deps:** `__argz_replace`, internal `str_append`, `argz_next`, `strstr`, `__strndup`, `__argz_add/append`.
- **Risks & study notes:** Complex memory/error paths; delayed-copy optimization reduces work but increases reasoning complexity.

### `sources/base-system/glibc/string/argz-stringify.c`
- **Purpose & role:** Converts argz internal separators to printable separator char.
- **Key symbols/config/deps:** `__argz_stringify`, `__strnlen`.
- **Risks & study notes:** Mutates in place; only safe for writable argz.

### `sources/base-system/glibc/string/argz.h`
- **Purpose & role:** Public API contract for argz operations and iteration behavior.
- **Key symbols/config/deps:** `error_t`, full `argz_*` prototypes, extern-inline `argz_next`.
- **Risks & study notes:** Header-level inline/ABI duality matters for compatibility; iteration examples define expected usage.

### `sources/base-system/glibc/string/basename.c`
- **Purpose & role:** GNU basename implementation returning pointer within input path.
- **Key symbols/config/deps:** `__basename`, `strrchr`, weak alias.
- **Risks & study notes:** No path normalization (e.g., trailing slashes behavior differs from POSIX `libgen` variants).

### `sources/base-system/glibc/string/bcopy.c`
- **Purpose & role:** Legacy BSD API wrapper.
- **Key symbols/config/deps:** `bcopy` delegates to `memmove`.
- **Risks & study notes:** Argument order reversal vs `memcpy` is historical footgun.

### `sources/base-system/glibc/string/bug-envz1.c`
- **Purpose & role:** Regression test for BZ #2703 in envz null-entry stripping behavior.
- **Key symbols/config/deps:** `argz_add_sep`, `envz_strip`, `envz_entry`, support test driver.
- **Risks & study notes:** Confirms null entries are removed while key/value entries remain intact.

### `sources/base-system/glibc/string/bug-strcoll1.c`
- **Purpose & role:** Regression for antisymmetry/consistency of `strcoll`.
- **Key symbols/config/deps:** `setlocale("en_US.ISO-8859-1")`, pairwise `strcoll`.
- **Risks & study notes:** Locale availability prerequisite; test ensures ordering sign is coherent.

### `sources/base-system/glibc/string/bug-strcoll2.c`
- **Purpose & role:** Regression for BZ #18589 locale-specific collation bugs (`cs_CZ`, `da_DK`).
- **Key symbols/config/deps:** `setlocale`, `strcoll`, `support/test-driver.c`.
- **Risks & study notes:** Locale data generation is mandatory; validates tricky language-specific sorting rules.

### `sources/base-system/glibc/string/bug-strncat1.c`
- **Purpose & role:** Regression around inline/fortify and truncating `strncat` semantics.
- **Key symbols/config/deps:** `__USE_STRING_INLINES`, GCC diagnostic suppression macros.
- **Risks & study notes:** Intentionally triggers compiler warnings; verifies concrete byte-level output.

### `sources/base-system/glibc/string/bug-strpbrk1.c`
- **Purpose & role:** Ensures argument side effects are preserved even when call result is optimized away.
- **Key symbols/config/deps:** `strpbrk (b++, "")`, diagnostic suppression.
- **Risks & study notes:** Compiler-optimization regression guard, not algorithmic correctness test.

### `sources/base-system/glibc/string/bug-strspn1.c`
- **Purpose & role:** Same pattern as `bug-strpbrk1` for `strspn`.
- **Key symbols/config/deps:** `strspn (b++, "")`.
- **Risks & study notes:** Protects observable side effects under aggressive optimization.

### `sources/base-system/glibc/string/bug-strtok1.c`
- **Purpose & role:** Regression for BZ #2126 tokenization edge behavior in `strtok`/`strtok_r`.
- **Key symbols/config/deps:** `strdupa`, delimiter variations, saved-pointer checks.
- **Risks & study notes:** Validates end-of-string handling and `save_ptr` final position contract.

### `sources/base-system/glibc/string/byteswap.h`
- **Purpose & role:** Public byte-swap API macros (`bswap_16/32/64`).
- **Key symbols/config/deps:** `<bits/byteswap.h>` backend, macro-only wrappers.
- **Risks & study notes:** Macro form is deliberate for optimization/constant folding.

### `sources/base-system/glibc/string/bzero.c`
- **Purpose & role:** Legacy zeroing API.
- **Key symbols/config/deps:** `__bzero` wraps `memset`, weak alias.
- **Risks & study notes:** May be optimized away by compiler in sensitive-data cases; prefer `explicit_bzero`.

### `sources/base-system/glibc/string/endian.h`
- **Purpose & role:** Endianness constants and host/network conversion macros.
- **Key symbols/config/deps:** `__BYTE_ORDER`, `htobe*`/`be*toh` macros using `__bswap_*` or identity helpers.
- **Risks & study notes:** Macro semantics depend on `__USE_MISC`; no runtime dispatch.

### `sources/base-system/glibc/string/envz.c`
- **Purpose & role:** Envz key/value API built atop argz blobs.
- **Key symbols/config/deps:** `envz_entry/get/add/remove/merge/strip`, separator `SEP='='`, uses `argz_delete`, `__argz_append`, `__argz_add`.
- **Risks & study notes:** Null-entry semantics are intentional (override marker). In-place edits require valid length bookkeeping.

### `sources/base-system/glibc/string/envz.h`
- **Purpose & role:** Public declarations for envz operations.
- **Key symbols/config/deps:** Includes `argz.h`, `error_t` APIs, pure attributes on query functions.
- **Risks & study notes:** API contract explicitly distinguishes `envz_entry` vs `envz_get` behavior for null entries.

### `sources/base-system/glibc/string/explicit_bzero.c`
- **Purpose & role:** Secure erase primitive resistant to dead-store elimination.
- **Key symbols/config/deps:** `explicit_bzero`, `memset`, inline asm memory barrier.
- **Risks & study notes:** Generic fallback; arch ports can override with optimized asm and checked variants.

### `sources/base-system/glibc/string/ffs.c`
- **Purpose & role:** `ffs` (first set bit) implementation with builtin or table fallback.
- **Key symbols/config/deps:** `USE_FFS_BUILTIN`, lookup table path, aliasing to `ffsl` on matching type widths.
- **Risks & study notes:** Bit-twiddling path is portability-sensitive; alias behavior depends on `ULONG_MAX`.

### `sources/base-system/glibc/string/ffsll.c`
- **Purpose & role:** `ffsll` implementation with builtin or fallback using `ffs`.
- **Key symbols/config/deps:** `USE_FFSLL_BUILTIN`, conditional alias to `ffsl`.
- **Risks & study notes:** Correctness depends on width assumptions (`32` split in fallback).

### `sources/base-system/glibc/string/inl-tester.c`
- **Purpose & role:** Test harness variant forcing string inlines.
- **Key symbols/config/deps:** `DO_STRING_INLINES`, `__USE_STRING_INLINES`, includes `tester.c`.
- **Risks & study notes:** Pairs with `noinl-tester.c` to compare inline vs out-of-line behavior.

### `sources/base-system/glibc/string/memccpy.c`
- **Purpose & role:** `memccpy` generic logic (copy until byte found).
- **Key symbols/config/deps:** `memchr`, `__mempcpy`, `memcpy`.
- **Risks & study notes:** Pointer arithmetic on found position is central; overlap remains undefined (as per API).

### `sources/base-system/glibc/string/memchr.c`
- **Purpose & role:** Optimized generic `memchr` scanning with word-at-a-time primitives.
- **Key symbols/config/deps:** `string-fz*` helpers, `PTR_ALIGN_DOWN`, `repeat_bytes`, overflow-safe `sadd`.
- **Risks & study notes:** Boundary/overflow handling is subtle and performance-critical.

### `sources/base-system/glibc/string/memcmp.c`
- **Purpose & role:** Core high-performance `memcmp` with aligned/unaligned fast paths.
- **Key symbols/config/deps:** `op_t`, `OPSIZ`, `MERGE`, `memcmp_common_alignment`, `memcmp_not_common_alignment`, aliases to `bcmp` and `__memcmpeq`.
- **Risks & study notes:** Very sensitive low-level code; changes risk regressions across endianness/alignment architectures.

### `sources/base-system/glibc/string/memcmpeq.c`
- **Purpose & role:** Placeholder build unit for archs with separate `__memcmpeq`.
- **Key symbols/config/deps:** No code; documents aliasing done in `memcmp.c`.
- **Risks & study notes:** Prevents build-graph divergence across architectures.

### `sources/base-system/glibc/string/memcpy.c`
- **Purpose & role:** Generic forward-copy `memcpy` using `memcopy.h` macros.
- **Key symbols/config/deps:** `BYTE_COPY_FWD`, `PAGE_COPY_FWD_MAYBE`, `WORD_COPY_FWD`, `OP_T_THRES`.
- **Risks & study notes:** Overlap undefined by design; heavy macro indirection hides target-specific behavior.

### `sources/base-system/glibc/string/memfrob.c`
- **Purpose & role:** GNU `memfrob` obfuscation (XOR 42).
- **Key symbols/config/deps:** Simple byte loop.
- **Risks & study notes:** Not cryptographic; reversible transform only.

### `sources/base-system/glibc/string/memmem.c`
- **Purpose & role:** Substring search in arbitrary memory with short-needle and hashed Horspool/Two-Way strategies.
- **Key symbols/config/deps:** `str-two-way.h`, `hash2`, fallback to `two_way_long_needle`.
- **Risks & study notes:** Complex algorithmic tuning; correctness/perf tradeoffs around shift table and long-needle threshold.

### `sources/base-system/glibc/string/memmove.c`
- **Purpose & role:** Overlap-safe memory copy with forward/backward paths.
- **Key symbols/config/deps:** `MEMCPY_OK_FOR_FWD_MEMMOVE`, `BYTE_COPY_*`, `WORD_COPY_*`, macro-templated naming.
- **Risks & study notes:** Unsigned overlap test is critical; reused by `bcopy` include path conventions.

### `sources/base-system/glibc/string/memory.h`
- **Purpose & role:** Compatibility header (`SVID`) forwarding to `<string.h>`.
- **Key symbols/config/deps:** Include guard, includes `<features.h>` and `<string.h>`.
- **Risks & study notes:** Mostly historical; minimal functional logic.

### `sources/base-system/glibc/string/mempcpy.c`
- **Purpose & role:** `mempcpy` implementation returning end pointer.
- **Key symbols/config/deps:** wraps `memcpy` then `+ len`; aliasing for `__mempcpy`/`mempcpy`.
- **Risks & study notes:** Inherits `memcpy` overlap constraints.

### `sources/base-system/glibc/string/memrchr.c`
- **Purpose & role:** Reverse byte search with word-at-a-time primitives.
- **Key symbols/config/deps:** `PTR_ALIGN_UP/DOWN`, `shift_find_last`, `index_last_eq`.
- **Risks & study notes:** Start/end masking correctness is subtle; n==0 fast path included.

### `sources/base-system/glibc/string/memset.c`
- **Purpose & role:** Generic `memset` optimized by alignment and unrolled word stores.
- **Key symbols/config/deps:** `op_t` fill word expansion, loop unrolling (8 words), `inhibit_loop_to_libcall`.
- **Risks & study notes:** Performance-critical baseline; target overrides may supersede.

### `sources/base-system/glibc/string/memset_explicit.c`
- **Purpose & role:** Secure explicit fill (non-elidable), returns `s`.
- **Key symbols/config/deps:** `memset_explicit`, memory barrier asm.
- **Risks & study notes:** Similar security intent as `explicit_bzero`; arch-specific checked variants may exist.

### `sources/base-system/glibc/string/noinl-tester.c`
- **Purpose & role:** Test harness variant disabling string inlines.
- **Key symbols/config/deps:** `__NO_STRING_INLINES`, includes `tester.c`.
- **Risks & study notes:** Used to catch divergence between header inlines and library functions.

### `sources/base-system/glibc/string/rawmemchr.c`
- **Purpose & role:** Unbounded search for byte (`rawmemchr`) with NUL-specialized path.
- **Key symbols/config/deps:** nonzero byte path calls `memchr(..., SIZE_MAX)`, NUL path uses `strlen`.
- **Risks & study notes:** Caller must guarantee target byte exists for non-NUL case; intentional warning suppressions.

### `sources/base-system/glibc/string/sigabbrev_np.c`
- **Purpose & role:** Returns non-portable signal abbreviation string.
- **Key symbols/config/deps:** `sigabbrev_np`, `__sys_sigabbrev`, `NSIG`, `array_length`.
- **Risks & study notes:** Returns `NULL` for out-of-range/unknown signals; ABI added in newer GLIBC versions.

### `sources/base-system/glibc/string/sigdescr_np.c`
- **Purpose & role:** Returns non-translated signal description string.
- **Key symbols/config/deps:** `__sigdescr_np`/`sigdescr_np`, `__sys_siglist`.
- **Risks & study notes:** Similar bounds behavior to `sigabbrev_np`; used by `strsignal`.

### `sources/base-system/glibc/string/stpcpy.c`
- **Purpose & role:** Optimized `stpcpy` returning pointer to terminating NUL.
- **Key symbols/config/deps:** aligned/unaligned word loops, `has_zero`, `MERGE`, helper `write_byte_from_word`.
- **Risks & study notes:** Alignment and byte-extraction logic is intricate; key primitive used by other copies.

### `sources/base-system/glibc/string/stpncpy.c`
- **Purpose & role:** `stpncpy` implementation (`strncpy` semantics + end pointer).
- **Key symbols/config/deps:** `__strnlen`, `memcpy`, `memset`.
- **Risks & study notes:** Correctly returns `dest+n` when no NUL in first `n` bytes; common misuse area.

### `sources/base-system/glibc/string/str-two-way.h`
- **Purpose & role:** Shared Two-Way substring-search framework (short/long needle variants, optional canonicalization).
- **Key symbols/config/deps:** macros `RETURN_TYPE`, `AVAILABLE`, `CMP_FUNC`, `CANON_ELEMENT`; `critical_factorization`, `two_way_*_needle`.
- **Risks & study notes:** Generic macro template is hard to reason about; foundational for `strstr`, `strcasestr`, `memmem`.

### `sources/base-system/glibc/string/stratcliff.c`
- **Purpose & role:** Stress test near page boundaries for many string/memory APIs.
- **Key symbols/config/deps:** `mmap/mprotect` guard pages, macro-parameterized function set, large combinational loops.
- **Risks & study notes:** Finds overread/overwrite boundary bugs; expensive and architecture-sensitive.

### `sources/base-system/glibc/string/strcasecmp.c`
- **Purpose & role:** Case-insensitive compare, locale-aware in libc builds.
- **Key symbols/config/deps:** `TOLOWER` macro maps to `tolower` or `__tolower_l`; optional extended locale model.
- **Risks & study notes:** Locale semantics differ from ASCII-only expectations.

### `sources/base-system/glibc/string/strcasecmp_l.c`
- **Purpose & role:** Locale-parameterized wrapper build of `strcasecmp` logic.
- **Key symbols/config/deps:** `USE_IN_EXTENDED_LOCALE_MODEL`, includes `strcasecmp.c`.
- **Risks & study notes:** Shared-source pattern minimizes drift but can complicate debug symbol mapping.

### `sources/base-system/glibc/string/strcasestr.c`
- **Purpose & role:** Case-insensitive substring search (byte-oriented).
- **Key symbols/config/deps:** Two-Way template with `CANON_ELEMENT=tolower`, `CMP_FUNC=__strncasecmp`.
- **Risks & study notes:** File warns results are unspecified in multibyte locales.

### `sources/base-system/glibc/string/strcat.c`
- **Purpose & role:** Basic concatenation via `strlen` + `strcpy`.
- **Key symbols/config/deps:** `STRCAT` macro path, hidden builtin def.
- **Risks & study notes:** No bounds checking; classic overflow risk at API level.

### `sources/base-system/glibc/string/strchr.c`
- **Purpose & role:** First-char search delegating to `__strchrnul`.
- **Key symbols/config/deps:** `strchr`, alias `index`.
- **Risks & study notes:** Relies on `__strchrnul` correctness/performance.

### `sources/base-system/glibc/string/strchrnul.c`
- **Purpose & role:** Find target char or terminal NUL using word scanning.
- **Key symbols/config/deps:** `find_zero_eq_all`, alignment helpers, alias `strchrnul`.
- **Risks & study notes:** Core primitive for several APIs; alignment-mask math is subtle.

### `sources/base-system/glibc/string/strcmp.c`
- **Purpose & role:** Optimized lexicographic compare with aligned/unaligned word loops.
- **Key symbols/config/deps:** `final_cmp`, `index_first_zero_ne`, `MERGE`, `has_zero`.
- **Risks & study notes:** Correct zero/difference detection ordering is critical for correctness.

### `sources/base-system/glibc/string/strcoll.c`
- **Purpose & role:** Locale-aware collation entrypoint using current locale.
- **Key symbols/config/deps:** `STRCOLL_L(...,_NL_CURRENT_LOCALE)`.
- **Risks & study notes:** Thin wrapper; real complexity in `strcoll_l.c`.

### `sources/base-system/glibc/string/strcoll_l.c`
- **Purpose & role:** Full locale collation algorithm with multi-pass rule/weight processing and backward-sequence handling.
- **Key symbols/config/deps:** locale tables (`_NL_COLLATE_*`), `coll_seq`, `get_next_seq`, `do_compare`, `findidx` from locale weight headers.
- **Risks & study notes:** Very high complexity and locale-data coupling; major hotspot for subtle correctness bugs (see strcoll regressions).

### `sources/base-system/glibc/string/strcpy.c`
- **Purpose & role:** `strcpy` implemented via `__stpcpy`.
- **Key symbols/config/deps:** disables `__stpcpy` redirect recursion, returns original dest.
- **Risks & study notes:** Overflow-prone API by contract; performance inherits `stpcpy`.

### `sources/base-system/glibc/string/strcspn.c`
- **Purpose & role:** Computes prefix length excluding reject-set chars using 256-byte table.
- **Key symbols/config/deps:** fast paths for short `reject`, table init via chunked `memset`, 4-byte probe loop.
- **Risks & study notes:** Table/probe arithmetic needs careful review; tuned for speed not simplicity.

### `sources/base-system/glibc/string/strdup.c`
- **Purpose & role:** Heap-duplicate string.
- **Key symbols/config/deps:** `strlen+1`, `malloc`, `memcpy`, aliases.
- **Risks & study notes:** Standard ENOMEM behavior; simple and widely depended on.

### `sources/base-system/glibc/string/strerror.c`
- **Purpose & role:** `strerror` wrapper using thread locale.
- **Key symbols/config/deps:** calls `__strerror_l(errnum, __libc_tsd_LOCALE)`.
- **Risks & study notes:** Locale/TLS behavior delegated to `strerror_l.c`.

### `sources/base-system/glibc/string/strerror_l.c`
- **Purpose & role:** Locale-specific error-string translation with TLS-managed dynamic buffer for unknown errors.
- **Key symbols/config/deps:** `translate` via `__uselocale`, `__get_errlist`, `__asprintf`, TLS `strerror_l_buf`, preserves `errno`.
- **Risks & study notes:** Allocation failure fallback logic and namespace-specific malloc constraints are notable.

### `sources/base-system/glibc/string/strerrordesc_np.c`
- **Purpose & role:** Non-portable direct error description lookup.
- **Key symbols/config/deps:** `__strerrordesc_np` returns `__get_errlist`.
- **Risks & study notes:** No translation; may return `NULL`.

### `sources/base-system/glibc/string/strerrorname_np.c`
- **Purpose & role:** Non-portable errno-name lookup (`"EINVAL"` style).
- **Key symbols/config/deps:** `strerrorname_np` returns `__get_errname`.
- **Risks & study notes:** Also may return `NULL` for unknown values.

### `sources/base-system/glibc/string/strfry.c`
- **Purpose & role:** Randomly shuffles string bytes (GNU extension).
- **Key symbols/config/deps:** static `random_data`, `random_bits` seed, Fisher-Yates-like swapping.
- **Risks & study notes:** Uses global static RNG state; not thread-hardened cryptographic randomness.

### `sources/base-system/glibc/string/string-inlines.c`
- **Purpose & role:** Backward-compat out-of-line definitions for symbols once provided as extern inlines.
- **Key symbols/config/deps:** `SHLIB_COMPAT`, `compat_symbol`, legacy `__str*_*c*`, `__mempcpy_small`/`__strcpy_small`/`__stpcpy_small`.
- **Risks & study notes:** ABI preservation critical; architecture-specific packing/unaligned branches are tricky.

### `sources/base-system/glibc/string/string.h`
- **Purpose & role:** Primary public `<string.h>` API and feature-gated declarations/macros/fortify hooks.
- **Key symbols/config/deps:** full function prototypes, GNU/POSIX/XOPEN conditionals, C++ overload blocks, fortify include, `strdupa`/`strndupa`, new APIs (`memset_explicit`, `strlcpy`, `strlcat`).
- **Risks & study notes:** Extremely compatibility-sensitive; macro/feature test matrix drives visible ABI/API surface.

### `sources/base-system/glibc/string/strings.h`
- **Purpose & role:** Public `<strings.h>` for BSD/legacy APIs and case-insensitive compares.
- **Key symbols/config/deps:** `bcmp/bcopy/bzero/index/rindex/ffs*`, `strcasecmp*`, locale variants.
- **Risks & study notes:** Feature-guard behavior differs from `<string.h>`; includes fortify for eligible APIs.

### `sources/base-system/glibc/string/strlcat.c`
- **Purpose & role:** Bounded concatenation API (`strlcat`) added in newer glibc.
- **Key symbols/config/deps:** `__strnlen`, `memcpy`, returns attempted total length.
- **Risks & study notes:** Handles `size==0` with `dest==NULL`; overlap is undefined per C string conventions.

### `sources/base-system/glibc/string/strlcpy.c`
- **Purpose & role:** Bounded copy API (`strlcpy`) with truncation reporting.
- **Key symbols/config/deps:** `strlen`, `memcpy`, explicit terminator write on truncation.
- **Risks & study notes:** Always returns source length; callers must check `>= size` for truncation.

### `sources/base-system/glibc/string/strlen.c`
- **Purpose & role:** Optimized `strlen` word-scanning implementation.
- **Key symbols/config/deps:** alignment down, zero-detection bit tricks from `string-fz*`.
- **Risks & study notes:** Fundamental hot path; any bug has broad impact.

### `sources/base-system/glibc/string/strncase.c`
- **Purpose & role:** `strncasecmp` implementation (locale-aware in libc).
- **Key symbols/config/deps:** shared pattern with `strcasecmp`, `TOLOWER`, `n` bound logic.
- **Risks & study notes:** Edge behavior at `n==0` and terminating NUL is important for API parity.

### `sources/base-system/glibc/string/strncase_l.c`
- **Purpose & role:** Locale-argument form of `strncasecmp`.
- **Key symbols/config/deps:** includes `strncase.c` with model macro.
- **Risks & study notes:** Same shared-source caveat as other `_l` wrappers.

### `sources/base-system/glibc/string/strncat.c`
- **Purpose & role:** Bounded append (`n` chars max) implementation.
- **Key symbols/config/deps:** `strlen`, `__strnlen`, `memcpy`, writes trailing NUL.
- **Risks & study notes:** Still unsafe if destination buffer is undersized; bounded by source chars, not dest capacity.

### `sources/base-system/glibc/string/strncmp.c`
- **Purpose & role:** Optimized bounded compare with aligned/unaligned word paths.
- **Key symbols/config/deps:** `final_cmp(w1,w2,n)`, `has_zero`, `MERGE`.
- **Risks & study notes:** Must correctly stop at `n` even if no NUL; tricky boundary math.

### `sources/base-system/glibc/string/strncpy.c`
- **Purpose & role:** Traditional `strncpy` semantics (copy then pad with NULs).
- **Key symbols/config/deps:** `__strnlen`, `memset`, `memcpy`.
- **Risks & study notes:** Non-terminating behavior when source length `>= n` is intentional and often misused.

### `sources/base-system/glibc/string/strndup.c`
- **Purpose & role:** Heap-duplicate with maximum length.
- **Key symbols/config/deps:** `__strnlen`, `malloc(len+1)`, `memcpy`, terminator set.
- **Risks & study notes:** Straightforward; ENOMEM returns `NULL`.

### `sources/base-system/glibc/string/strnlen.c`
- **Purpose & role:** Bounded length scan.
- **Key symbols/config/deps:** uses `memchr(str,'\0',maxlen)`.
- **Risks & study notes:** Minimal but central helper used across many bounded APIs.

### `sources/base-system/glibc/string/strpbrk.c`
- **Purpose & role:** Finds first character in `s` that belongs to `accept`.
- **Key symbols/config/deps:** implemented via `strcspn`.
- **Risks & study notes:** Correctness depends on `strcspn`; simple wrapper.

### `sources/base-system/glibc/string/strrchr.c`
- **Purpose & role:** Last occurrence search including terminating NUL support.
- **Key symbols/config/deps:** `__memrchr(s,c,strlen(s)+1)`, alias `rindex`.
- **Risks & study notes:** Leverages memrchr performance/accuracy.

### `sources/base-system/glibc/string/strsep.c`
- **Purpose & role:** Tokenizer that updates caller pointer and preserves empty fields.
- **Key symbols/config/deps:** `strcspn`, aliases `__strsep`, `__strsep_g`.
- **Risks & study notes:** Destructive (writes NUL); unlike `strtok`, no static state.

### `sources/base-system/glibc/string/strsignal.c`
- **Purpose & role:** Returns translated signal description; formats unknown/realtime cases.
- **Key symbols/config/deps:** `__sigdescr_np`, `_()` i18n, TLS `strsignal_buf`, `__asprintf`.
- **Risks & study notes:** Allocation failure fallback paths and namespace malloc constraints mirror `strerror_l` concerns.

### `sources/base-system/glibc/string/strspn.c`
- **Purpose & role:** Computes prefix length containing only accept-set chars.
- **Key symbols/config/deps:** 256-byte lookup table, short fast paths, 4-byte loop.
- **Risks & study notes:** Performance-oriented table math; careful with off-by-one logic.

### `sources/base-system/glibc/string/strstr.c`
- **Purpose & role:** Main substring search with specialized tiny-needle handlers and hashed Horspool/Two-Way strategy.
- **Key symbols/config/deps:** `strstr2/strstr3`, `hash2`, `two_way_long_needle`, rolling haystack extension via `__strnlen`.
- **Risks & study notes:** Complex control flow; performance heuristics and correctness both depend on subtle boundary checks.

### `sources/base-system/glibc/string/strtok.c`
- **Purpose & role:** Non-reentrant tokenizer wrapper over `__strtok_r` with static state.
- **Key symbols/config/deps:** static `olds`.
- **Risks & study notes:** Not thread-safe/reentrant by design.

### `sources/base-system/glibc/string/strtok_r.c`
- **Purpose & role:** Reentrant tokenizer core.
- **Key symbols/config/deps:** uses `strspn`/`strcspn`, updates `save_ptr`, weak alias.
- **Risks & study notes:** Behavior on empty tokens/delimiters is contract-critical and regression-tested (`bug-strtok1.c`).

### `sources/base-system/glibc/string/strverscmp.c`
- **Purpose & role:** Version-aware string comparison treating digit runs numerically.
- **Key symbols/config/deps:** finite-state tables `next_state` and `result_type`, digit-class transitions.
- **Risks & study notes:** Compact DFA logic is subtle; small edits can alter ordering semantics unexpectedly.

### `sources/base-system/glibc/string/strxfrm.c`
- **Purpose & role:** Locale collation key transformation wrapper using current locale.
- **Key symbols/config/deps:** delegates to `__strxfrm_l`.
- **Risks & study notes:** Thin entrypoint; correctness/perf mainly in locale-specific backend.

