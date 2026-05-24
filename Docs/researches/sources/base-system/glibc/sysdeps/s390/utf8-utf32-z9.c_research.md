# Research: sources/base-system/glibc/sysdeps/s390/utf8-utf32-z9.c

Source group: `group-003004-cb8b860b316d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/s390/utf8-utf32-z9.c`
- **Purpose & role:** s390 gconv module for UTF-8 `<->` UTF-32BE/internal conversion, including BOM emission and iconv loop wiring.
- **Key symbols/config:** `gconv_init/gconv_end`, `enum direction`, `struct utf8_data`, `HAVE_FROM_*` / `HAVE_TO_*` feature gates, `FROM_LOOP_*` and `TO_LOOP_*` loop selectors, `HARDWARE_CONVERT`, `BODY_FROM_*`, `BODY_TO_*`.
- **Dependencies:** glibc gconv/iconv framework (`<gconv.h>`, `<iconv/loop.c>`, `<iconv/skeleton.c>`), s390 asm (`cu14`, `cu41`, z13 vector ops), multiarch macros.
- **Risks:** behavior depends heavily on build-time arch macros and runtime dispatch paths; C path still handles 5/6-byte UTF-8 legacy forms while hardware paths focus modern UTF-8 ranges; subtle state/error handling around incomplete input and illegal sequences.
- **Study notes:** this is a macro-generated multi-implementation file; read in order: init/direction setup -> shared state macros -> C loops -> CU loops -> VX loops -> optional skeleton include.

### `sources/base-system/glibc/sysdeps/s390/wcpcpy-c.c`
- **Purpose & role:** binds generic `wcsmbs/wcpcpy.c` as the s390 C fallback implementation.
- **Key symbols/config:** `HAVE_WCPCPY_C`, `HAVE_WCPCPY_IFUNC`, `HAVE_WCPCPY_Z13`, `#define WCPCPY WCPCPY_C`.
- **Dependencies:** `<ifunc-wcpcpy.h>`, generic wide-string implementation file.
- **Risks:** minimal logic here; correctness lives in generic file and resolver wiring.
- **Study notes:** standard s390 pattern: tiny C wrapper used as named fallback target.

### `sources/base-system/glibc/sysdeps/s390/wcpcpy-vx.S`
- **Purpose & role:** z13 vector-optimized `wcpcpy`; copies wide string and returns pointer to terminating null in destination.
- **Key symbols/config:** `ENTRY(WCPCPY_Z13)`, vector search/copy loop with `vfenezf(s)`, `vst/vstl`, alignment checks, fallback to `WCPCPY_C`.
- **Dependencies:** z13 vector ISA, `sysdep.h`, `asm-syntax.h`, ifunc header macros.
- **Risks:** requires 4-byte-aligned source for fast path; complex branch structure around boundary and zero detection.
- **Study notes:** near-twin of `wcscpy-vx.S` with return-value adjustment (`pointer to end` semantics).

### `sources/base-system/glibc/sysdeps/s390/wcpcpy.c`
- **Purpose & role:** IFUNC resolver for `__wcpcpy`/`wcpcpy`.
- **Key symbols/config:** `s390_libc_ifunc_expr`, select `WCPCPY_Z13` when `hwcap & HWCAP_S390_VX`, else `WCPCPY_DEFAULT`.
- **Dependencies:** `<ifunc-resolve.h>`, `<wchar.h>`, backend symbols `WCPCPY_C`, `WCPCPY_Z13`.
- **Risks:** resolver misconfiguration would route wrong backend; logic itself is simple.
- **Study notes:** canonical resolver template reused across most files in this group.

### `sources/base-system/glibc/sysdeps/s390/wcpncpy-c.c`
- **Purpose & role:** C fallback wrapper for `wcpncpy`.
- **Key symbols/config:** `WCPNCPY`, `WCPNCPY_C`, `HAVE_WCPNCPY_*`.
- **Dependencies:** `<ifunc-wcpncpy.h>`, `wcsmbs/wcpncpy.c`.
- **Risks:** none beyond generic implementation correctness.
- **Study notes:** same wrapper pattern as `wcpcpy-c.c`.

### `sources/base-system/glibc/sysdeps/s390/wcpncpy-vx.S`
- **Purpose & role:** z13 vector `wcpncpy`: copy up to `n`, zero-fill remainder, return end pointer or `dest+n`.
- **Key symbols/config:** `ENTRY(WCPNCPY_Z13)`, maxlen byte conversion (`n<<2` with overflow clamp), vector scan/copy, explicit zero-fill loops (`mvc`/`exrl`), fallback.
- **Dependencies:** z13 vector ops; shared asm infrastructure headers.
- **Risks:** high complexity around remaining-length math and zero-fill boundaries; alignment prerequisite on source for fast path.
- **Study notes:** good file to study bounded wide-string copy semantics under vectorization.

### `sources/base-system/glibc/sysdeps/s390/wcpncpy.c`
- **Purpose & role:** IFUNC dispatch for `__wcpncpy`/`wcpncpy`.
- **Key symbols/config:** `s390_libc_ifunc_expr` with VX capability check.
- **Dependencies:** ifunc headers + backend symbol declarations.
- **Risks:** low; standard dispatch.
- **Study notes:** mirrors `wcpcpy.c`.

### `sources/base-system/glibc/sysdeps/s390/wcscat-c.c`
- **Purpose & role:** C fallback wrapper for `wcscat`.
- **Key symbols/config:** `WCSCAT`, `WCSCAT_C`, `HAVE_WCSCAT_*`.
- **Dependencies:** `<ifunc-wcscat.h>`, `wcsmbs/wcscat.c`.
- **Risks:** none local.
- **Study notes:** same wrapper form.

### `sources/base-system/glibc/sysdeps/s390/wcscat-vx.S`
- **Purpose & role:** z13 vector `wcscat`: vectorized `wcslen(dest)` then vectorized `wcscpy` of `src`.
- **Key symbols/config:** `ENTRY(WCSCAT_Z13)`, two-phase flow (`.Llen_*` then `.Lcpy_*`), alignment checks for both pointers, fallback.
- **Dependencies:** z13 vector instructions and helper macros.
- **Risks:** requires both src/dst alignment in fast path; combined algorithm means bugs can come from either length or copy subroutine logic.
- **Study notes:** explicit composition of two primitives in one assembly body.

### `sources/base-system/glibc/sysdeps/s390/wcscat.c`
- **Purpose & role:** IFUNC resolver for `__wcscat`/`wcscat`.
- **Key symbols/config:** choose `WCSCAT_Z13` when VX available.
- **Dependencies:** ifunc resolver infra.
- **Risks:** low.
- **Study notes:** same resolver pattern.

### `sources/base-system/glibc/sysdeps/s390/wcschr-c.c`
- **Purpose & role:** C fallback wrapper for `wcschr`, with special shared-lib alias/hiding handling.
- **Key symbols/config:** `WCSCHR`, custom `static_weak_alias/libc_hidden_def` redefinitions, conditional `__GI_wcschr` mapping when no min-z13 baseline.
- **Dependencies:** `<ifunc-wcschr.h>`, `wcsmbs/wcschr.c`, glibc symbol-version macros.
- **Risks:** symbol alias plumbing is subtle and ABI-sensitive.
- **Study notes:** one of the files where symbol-visibility compatibility logic is nontrivial.

### `sources/base-system/glibc/sysdeps/s390/wcschr-vx.S`
- **Purpose & role:** z13 vector `wcschr`: find first `c` or return null if only terminator encountered first.
- **Key symbols/config:** `vfeezfs` equal-or-zero search with replicated `c`, condition-code-based `c` vs `0` handling, fallback on misalignment.
- **Dependencies:** z13 vector ISA and ifunc headers.
- **Risks:** correctness depends on cc interpretation (`je/jno/jh`) and null-character edge case.
- **Study notes:** concise example of vector predicate search on null-terminated wide strings.

### `sources/base-system/glibc/sysdeps/s390/wcschr.c`
- **Purpose & role:** IFUNC resolver for `__wcschr` with redirected declarations to avoid header conflicts.
- **Key symbols/config:** `__redirect_wcschr`, `__redirect___wcschr`, `s390_libc_ifunc_expr`.
- **Dependencies:** `<wchar.h>`, `<ifunc-resolve.h>`.
- **Risks:** redirect macro misuse can break prototypes/symbols.
- **Study notes:** demonstrates glibc redirect pattern for overloaded symbol names.

### `sources/base-system/glibc/sysdeps/s390/wcschrnul-c.c`
- **Purpose & role:** C fallback wrapper for `wcschrnul`.
- **Key symbols/config:** `WCSCHRNUL`, `WCSCHRNUL_C`.
- **Dependencies:** `<ifunc-wcschrnul.h>`, `wcsmbs/wcschrnul.c`.
- **Risks:** none local.
- **Study notes:** basic wrapper file.

### `sources/base-system/glibc/sysdeps/s390/wcschrnul-vx.S`
- **Purpose & role:** z13 vector `wcschrnul`: returns first `c` or terminating null pointer.
- **Key symbols/config:** similar loop shape to `wcschr-vx.S` but unconditional pointer return (no null return path).
- **Dependencies:** z13 vector ISA.
- **Risks:** alignment-gated fast path; fallback path coverage required.
- **Study notes:** compare against `wcschr-vx.S` to see semantic difference implemented with minimal control-flow delta.

### `sources/base-system/glibc/sysdeps/s390/wcschrnul.c`
- **Purpose & role:** IFUNC resolver for `__wcschrnul`/`wcschrnul`.
- **Key symbols/config:** `WCSCHRNUL_Z13` selection on `HWCAP_S390_VX`.
- **Dependencies:** ifunc infra.
- **Risks:** low.
- **Study notes:** standard resolver.

### `sources/base-system/glibc/sysdeps/s390/wcscmp-c.c`
- **Purpose & role:** C fallback wrapper for `wcscmp`, including hidden-symbol tweaks for shared libc.
- **Key symbols/config:** `WCSCMP`, overridden `weak_alias`, custom `libc_hidden_def`.
- **Dependencies:** `<ifunc-wcscmp.h>`, `wcsmbs/wcscmp.c`.
- **Risks:** ABI/symbol-visibility plumbing complexity.
- **Study notes:** same compatibility theme as `wcschr-c.c`.

### `sources/base-system/glibc/sysdeps/s390/wcscmp-vx.S`
- **Purpose & role:** z13 vector `wcscmp` for null-terminated wide strings.
- **Key symbols/config:** repeated `vlbb/lcbb` chunks, handling partial loads at page boundaries, `vfenezfs` compare+zero search, signed re-compare of differing element before returning ±1/0.
- **Dependencies:** vector ISA and glibc asm macros.
- **Risks:** difficult boundary logic when either string crosses 4K page boundary and is unaligned.
- **Study notes:** explicitly corrects unsigned vector-compare behavior by scalar signed compare at mismatch index.

### `sources/base-system/glibc/sysdeps/s390/wcscmp.c`
- **Purpose & role:** IFUNC resolver for `__wcscmp`/`wcscmp` with redirect macro for internal declaration.
- **Key symbols/config:** `__redirect___wcscmp`, `s390_libc_ifunc_expr`.
- **Dependencies:** ifunc headers.
- **Risks:** low.
- **Study notes:** standard dispatcher with redirect form.

### `sources/base-system/glibc/sysdeps/s390/wcscpy-c.c`
- **Purpose & role:** C fallback wrapper for `wcscpy`.
- **Key symbols/config:** `WCSCPY`, `WCSCPY_C`.
- **Dependencies:** `<ifunc-wcscpy.h>`, `wcsmbs/wcscpy.c`.
- **Risks:** none local.
- **Study notes:** same wrapper pattern.

### `sources/base-system/glibc/sysdeps/s390/wcscpy-vx.S`
- **Purpose & role:** z13 vector `wcscpy` implementation.
- **Key symbols/config:** aligned scanning/copy loop with `vfenezf(s)` and chunked `vst`; fallback for unaligned source.
- **Dependencies:** z13 vector facilities.
- **Risks:** assumes source alignment for fast path; pointer math around boundary-alignment is subtle.
- **Study notes:** baseline copy kernel reused conceptually by `wcpcpy`/`wcscat` variants.

### `sources/base-system/glibc/sysdeps/s390/wcscpy.c`
- **Purpose & role:** IFUNC resolver for `wcscpy`/`__wcscpy`, plus alias/hide declarations.
- **Key symbols/config:** `s390_libc_ifunc_expr (wcscpy, __wcscpy, ...)`, `weak_alias`, `libc_hidden_def`.
- **Dependencies:** ifunc infra, backend symbols.
- **Risks:** dual public/internal symbol mapping must remain consistent.
- **Study notes:** slight variation from resolvers that anchor on `__foo` only.

### `sources/base-system/glibc/sysdeps/s390/wcscspn-c.c`
- **Purpose & role:** C fallback wrapper for `wcscspn`.
- **Key symbols/config:** `WCSCSPN`, `WCSCSPN_C`.
- **Dependencies:** `<ifunc-wcscspn.h>`, `wcsmbs/wcscspn.c`.
- **Risks:** none local.
- **Study notes:** boilerplate wrapper.

### `sources/base-system/glibc/sysdeps/s390/wcscspn-vx.S`
- **Purpose & role:** z13 vector `wcscspn` with two algorithms: fast one-vector reject set, slow multi-vector reject set.
- **Key symbols/config:** `vfaezfs` fast path; slow path uses rolling match masks (`vfaef`, `vo`, `vfeef`) and reject-part preparation when null appears.
- **Dependencies:** vector ISA, extensive condition-code handling, saved regs in vector registers.
- **Risks:** highest complexity among string-search files; multi-part reject handling and page-boundary cases are error-prone.
- **Study notes:** important file for understanding glibc’s adaptive algorithm selection based on small vs large character sets.

### `sources/base-system/glibc/sysdeps/s390/wcscspn.c`
- **Purpose & role:** IFUNC resolver for `wcscspn`.
- **Key symbols/config:** `WCSCSPN_Z13` chosen on VX hwcap.
- **Dependencies:** ifunc resolver infra.
- **Risks:** low.
- **Study notes:** pure dispatcher.

### `sources/base-system/glibc/sysdeps/s390/wcslen-c.c`
- **Purpose & role:** C fallback wrapper for `wcslen`.
- **Key symbols/config:** `WCSLEN`, `WCSLEN_C`.
- **Dependencies:** `<ifunc-wcslen.h>`, `wcsmbs/wcslen.c`.
- **Risks:** none local.
- **Study notes:** standard wrapper.

### `sources/base-system/glibc/sysdeps/s390/wcslen-vx.S`
- **Purpose & role:** z13 vector `wcslen`.
- **Key symbols/config:** boundary-safe initial load (`vlbb/lcbb`), aligned 64-byte scanning loop, zero index extraction, byte->wchar conversion via `>>2`.
- **Dependencies:** z13 vector instructions.
- **Risks:** fast path requires 4-byte aligned pointer; fallback path critical for odd alignment.
- **Study notes:** core primitive reused conceptually in concat implementations.

### `sources/base-system/glibc/sysdeps/s390/wcslen.c`
- **Purpose & role:** IFUNC resolver for `__wcslen`/`wcslen`.
- **Key symbols/config:** `s390_libc_ifunc_expr`.
- **Dependencies:** ifunc headers.
- **Risks:** low.
- **Study notes:** canonical resolver.

### `sources/base-system/glibc/sysdeps/s390/wcsncat-c.c`
- **Purpose & role:** C fallback wrapper for `wcsncat`.
- **Key symbols/config:** `WCSNCAT`, `WCSNCAT_C`.
- **Dependencies:** `<ifunc-wcsncat.h>`, `wcsmbs/wcsncat.c`.
- **Risks:** none local.
- **Study notes:** wrapper.

### `sources/base-system/glibc/sysdeps/s390/wcsncat-vx.S`
- **Purpose & role:** z13 vector `wcsncat`: compute end of dest, copy up to `n` from src, always append null.
- **Key symbols/config:** combines `wcslen`-like and `wcsncpy`-like logic; `n` widened to bytes with overflow clamp; explicit null store past copied range when source longer than `n`.
- **Dependencies:** vector ISA, saved temp registers in `v31`, fallback to C for unaligned pointers.
- **Risks:** very dense control flow; off-by-one/null-termination correctness and boundary handling are key risk points.
- **Study notes:** effectively “len + bounded copy + terminate” in one vector routine.

### `sources/base-system/glibc/sysdeps/s390/wcsncat.c`
- **Purpose & role:** IFUNC resolver for `wcsncat`.
- **Key symbols/config:** z13/VX conditional target selection.
- **Dependencies:** ifunc infrastructure.
- **Risks:** low.
- **Study notes:** dispatcher only.

### `sources/base-system/glibc/sysdeps/s390/wcsncmp-c.c`
- **Purpose & role:** C fallback wrapper for `wcsncmp`.
- **Key symbols/config:** `WCSNCMP`, `WCSNCMP_C`.
- **Dependencies:** `<ifunc-wcsncmp.h>`, `wcsmbs/wcsncmp.c`.
- **Risks:** none local.
- **Study notes:** wrapper.

### `sources/base-system/glibc/sysdeps/s390/wcsncmp-vx.S`
- **Purpose & role:** z13 vector `wcsncmp` (bounded string compare with early stop on null or difference).
- **Key symbols/config:** byte-count conversion for `n`, boundary-aware vector loads, last-compare window logic to ignore mismatches past `n`, signed scalar re-compare.
- **Dependencies:** vector ISA and cc-heavy branching.
- **Risks:** correctness sensitive near exact boundary where `current_len` crosses `n`.
- **Study notes:** compare with `wcscmp-vx.S`; this file adds explicit bounded-region filtering.

### `sources/base-system/glibc/sysdeps/s390/wcsncmp.c`
- **Purpose & role:** IFUNC resolver for `wcsncmp`.
- **Key symbols/config:** `s390_libc_ifunc_expr (wcsncmp, wcsncmp, ...)`.
- **Dependencies:** ifunc resolver headers.
- **Risks:** low.
- **Study notes:** same pattern.

### `sources/base-system/glibc/sysdeps/s390/wcsncpy-c.c`
- **Purpose & role:** C fallback wrapper for `wcsncpy`.
- **Key symbols/config:** `WCSNCPY`, `WCSNCPY_C`.
- **Dependencies:** `<ifunc-wcsncpy.h>`, `wcsmbs/wcsncpy.c`.
- **Risks:** none local.
- **Study notes:** wrapper.

### `sources/base-system/glibc/sysdeps/s390/wcsncpy-vx.S`
- **Purpose & role:** z13 vector `wcsncpy`: copy up to `n`, zero-fill if source shorter.
- **Key symbols/config:** `n`->byte conversion with clamp, alignment and chunk loops, zero-fill using block `mvc` and tail `exrl`.
- **Dependencies:** vector ops + classic string instructions for fill.
- **Risks:** complex zero-fill/count bookkeeping; alignment requirement on source fast path.
- **Study notes:** close sibling of `wcpncpy-vx.S` but return value differs (`dest`).

### `sources/base-system/glibc/sysdeps/s390/wcsncpy.c`
- **Purpose & role:** IFUNC resolver for `__wcsncpy`/`wcsncpy`.
- **Key symbols/config:** selects `WCSNCPY_Z13` on VX.
- **Dependencies:** ifunc infra.
- **Risks:** low.
- **Study notes:** standard dispatcher.

### `sources/base-system/glibc/sysdeps/s390/wcsnlen-c.c`
- **Purpose & role:** C fallback wrapper for `wcsnlen`.
- **Key symbols/config:** `WCSNLEN`, `WCSNLEN_C`.
- **Dependencies:** `<ifunc-wcsnlen.h>`, `wcsmbs/wcsnlen.c`.
- **Risks:** none local.
- **Study notes:** wrapper.

### `sources/base-system/glibc/sysdeps/s390/wcsnlen-vx.S`
- **Purpose & role:** z13 vector `wcsnlen`: scan until null or maxlen, whichever first.
- **Key symbols/config:** maxlen byte conversion/clamp, initial boundary-limited search, 64-byte aligned loops plus short tail loop, return `min(found,max)`.
- **Dependencies:** vector ISA and scalar min logic.
- **Risks:** tail paths around `<64` bytes and exact maxlen boundary are subtle.
- **Study notes:** useful reference for bounded scanning pattern with vector fallback.

### `sources/base-system/glibc/sysdeps/s390/wcsnlen.c`
- **Purpose & role:** IFUNC resolver for `__wcsnlen`/`wcsnlen`.
- **Key symbols/config:** `s390_libc_ifunc_expr`.
- **Dependencies:** ifunc resolver infra.
- **Risks:** low.
- **Study notes:** canonical.

### `sources/base-system/glibc/sysdeps/s390/wcspbrk-c.c`
- **Purpose & role:** C fallback wrapper for `wcspbrk` with shared-lib hidden symbol compatibility logic.
- **Key symbols/config:** `WCSPBRK`, custom `libc_hidden_def` depending on min-z13 baseline.
- **Dependencies:** `<ifunc-wcspbrk.h>`, `wcsmbs/wcspbrk.c`.
- **Risks:** symbol-version/hidden alias plumbing complexity.
- **Study notes:** similar compatibility treatment as `wcsspn`/`wcschr` wrappers.

### `sources/base-system/glibc/sysdeps/s390/wcspbrk-vx.S`
- **Purpose & role:** z13 vector `wcspbrk` with fast one-vector accept-set and slow multi-vector accept-set algorithm.
- **Key symbols/config:** fast `vfaezfs`; slow path builds global match mask over accept chunks (`vfaef`, `vo`), handles accept empty/null cases, returns pointer or null.
- **Dependencies:** vector ISA, accept-string part preparation logic, saved regs in vectors.
- **Risks:** high branch complexity; correctness hinges on null-handling in both search and accept-set streams.
- **Study notes:** companion to `wcscspn-vx.S`/`wcsspn-vx.S`, but pointer-return semantics.

### `sources/base-system/glibc/sysdeps/s390/wcspbrk.c`
- **Purpose & role:** IFUNC resolver for `wcspbrk` using redirect symbol.
- **Key symbols/config:** `__redirect_wcspbrk`, `s390_libc_ifunc_expr`.
- **Dependencies:** ifunc headers.
- **Risks:** low.
- **Study notes:** redirect-based resolver variant.

### `sources/base-system/glibc/sysdeps/s390/wcsrchr-c.c`
- **Purpose & role:** C fallback wrapper for `wcsrchr`.
- **Key symbols/config:** `WCSRCHR`, `WCSRCHR_C`.
- **Dependencies:** `<ifunc-wcsrchr.h>`, `wcsmbs/wcsrchr.c`.
- **Risks:** none local.
- **Study notes:** simple wrapper.

### `sources/base-system/glibc/sysdeps/s390/wcsrchr-vx.S`
- **Purpose & role:** z13 vector `wcsrchr`: find last occurrence of `c` in null-terminated wide string.
- **Key symbols/config:** tracks latest matching block (`v19` + offset), distinguishes found-char vs found-zero via cc, reverses bytes with `vperm` mask to locate last match before terminator.
- **Dependencies:** vector ISA; custom permute mask data.
- **Risks:** one of the trickier search routines due to “last occurrence before zero” semantics and reversed-index math.
- **Study notes:** strong example of post-processing a match block after end-of-string detection.

### `sources/base-system/glibc/sysdeps/s390/wcsrchr.c`
- **Purpose & role:** IFUNC resolver for `wcsrchr`.
- **Key symbols/config:** `WCSRCHR_Z13` when VX present.
- **Dependencies:** ifunc infrastructure.
- **Risks:** low.
- **Study notes:** dispatcher only.

### `sources/base-system/glibc/sysdeps/s390/wcsspn-c.c`
- **Purpose & role:** C fallback wrapper for `wcsspn` with shared-lib hidden symbol compatibility logic.
- **Key symbols/config:** `WCSSPN`, custom `libc_hidden_def` for non-min-z13 builds.
- **Dependencies:** `<ifunc-wcsspn.h>`, `wcsmbs/wcsspn.c`.
- **Risks:** ABI aliasing complexity.
- **Study notes:** same compatibility pattern as `wcspbrk-c.c`.

### `sources/base-system/glibc/sysdeps/s390/wcsspn-vx.S`
- **Purpose & role:** z13 vector `wcsspn` with fast one-vector accept and slow multi-vector accept handling.
- **Key symbols/config:** fast `vfaezfs` (mismatch/zero detection), slow path accumulates match mask across accept chunks until mismatch or terminator.
- **Dependencies:** vector ISA, careful loaded-byte-count and zero-index checks.
- **Risks:** high complexity in slow path state machine and boundary cases.
- **Study notes:** conceptual inverse of `wcscspn-vx.S` (accept vs reject logic).

### `sources/base-system/glibc/sysdeps/s390/wcsspn.c`
- **Purpose & role:** IFUNC resolver for `wcsspn` using redirect symbol.
- **Key symbols/config:** `__redirect_wcsspn`, `s390_libc_ifunc_expr`.
- **Dependencies:** ifunc headers.
- **Risks:** low.
- **Study notes:** standard resolver variant.

### `sources/base-system/glibc/sysdeps/s390/wmemchr-c.c`
- **Purpose & role:** C fallback wrapper for `wmemchr`, plus shared-lib symbol/hidden alias customizations.
- **Key symbols/config:** `WMEMCHR`, overridden `weak_alias`, custom `libc_hidden_def` with `__GI_wmemchr`/`__GI___wmemchr`.
- **Dependencies:** `<ifunc-wmemchr.h>`, `wcsmbs/wmemchr.c`.
- **Risks:** symbol-export compatibility logic is subtle.
- **Study notes:** similar to `wcschr-c.c` symbol handling.

### `sources/base-system/glibc/sysdeps/s390/wmemchr-vx.S`
- **Purpose & role:** z13 vector `wmemchr` over bounded wide-memory region (`n`, not null-terminated).
- **Key symbols/config:** replicate search char, maxlen byte conversion, 64-byte loop + last-window compare to avoid reading beyond logical bound.
- **Dependencies:** vector ISA and bounded-compare bookkeeping.
- **Risks:** boundary math around last compare window (`current_len - n`) is critical.
- **Study notes:** compare with `wcsncmp-vx.S` for similar bounded-tail filtering technique.

### `sources/base-system/glibc/sysdeps/s390/wmemchr.c`
- **Purpose & role:** IFUNC resolver for `__wmemchr`/`wmemchr` with redirects.
- **Key symbols/config:** `__redirect_wmemchr`, `__redirect___wmemchr`, `s390_libc_ifunc_expr`.
- **Dependencies:** ifunc resolver infra.
- **Risks:** low.
- **Study notes:** redirect resolver template.

### `sources/base-system/glibc/sysdeps/s390/wmemcmp-c.c`
- **Purpose & role:** C fallback wrapper for `wmemcmp`.
- **Key symbols/config:** `WMEMCMP`, `WMEMCMP_C`.
- **Dependencies:** `<ifunc-wmemcmp.h>`, `wcsmbs/wmemcmp.c`.
- **Risks:** none local.
- **Study notes:** thin wrapper.

### `sources/base-system/glibc/sysdeps/s390/wmemcmp-vx.S`
- **Purpose & role:** z13 vector `wmemcmp` for bounded arrays (not null-terminated).
- **Key symbols/config:** byte-count conversion/clamp, 64-byte then 16-byte loops, tail via `vll`, mismatch detection with `vfenef(s)`, signed scalar re-compare for return sign.
- **Dependencies:** vector ISA and mixed vector/scalar compare handling.
- **Risks:** signedness correction step is essential; missing it would produce wrong ordering for negative `wchar_t`.
- **Study notes:** cleaner than string variants since no terminator semantics.

### `sources/base-system/glibc/sysdeps/s390/wmemcmp.c`
- **Purpose & role:** IFUNC resolver for `__wmemcmp`/`wmemcmp`.
- **Key symbols/config:** `WMEMCMP_Z13` selected on `HWCAP_S390_VX`.
- **Dependencies:** ifunc resolver infra.
- **Risks:** low.
- **Study notes:** standard dispatcher.

### `sources/base-system/glibc/sysdeps/s390/wmemset-c.c`
- **Purpose & role:** C fallback wrapper for `wmemset` with shared-lib alias/hiding customizations.
- **Key symbols/config:** `WMEMSET`, overridden `weak_alias`, conditional `libc_hidden_def` aliases for `__GI_wmemset` / `__GI___wmemset`.
- **Dependencies:** `<ifunc-wmemset.h>`, `wcsmbs/wmemset.c`.
- **Risks:** ABI symbol plumbing complexity.
- **Study notes:** same compatibility macro pattern as `wmemchr-c.c`.

### `sources/base-system/glibc/sysdeps/s390/wmemset-vx.S`
- **Purpose & role:** z13 vector `wmemset`: fill `n` wide chars with constant and return original dest.
- **Key symbols/config:** broadcast `wc` into vector, byte-count conversion/clamp, destination alignment, bulk stores (`vstm`/`vst`) and tail `vstl`, fallback for unaligned non-wchar pointers.
- **Dependencies:** vector ISA, saved return pointer in `v31`.
- **Risks:** alignment assumptions and byte-count overflow clamping are critical for safety.
- **Study notes:** representative high-throughput fill kernel with hierarchical block sizes (256/32/16/tail).

### `sources/base-system/glibc/sysdeps/s390/wmemset.c`
- **Purpose & role:** IFUNC resolver for `__wmemset`/`wmemset` with redirects.
- **Key symbols/config:** `__redirect_wmemset`, `__redirect___wmemset`, `s390_libc_ifunc_expr`.
- **Dependencies:** ifunc framework.
- **Risks:** low.
- **Study notes:** completes the recurring triad pattern: `*-c.c` fallback wrapper, `*-vx.S` optimized backend, `*.c` resolver.

