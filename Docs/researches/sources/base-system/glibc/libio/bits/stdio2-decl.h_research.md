# Research: sources/base-system/glibc/libio/bits/stdio2-decl.h

Source group: `group-002360-776dc35257f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/libio/bits/stdio-ldbl.h`

**Purpose**
- Declares long-double ABI redirections for stdio APIs when `long double` compatibility mode is active (`-mlong-double-64`, `__LDBL_COMPAT`, or float128 redirection mode).
- Ensures `<stdio.h>` symbols resolve to ABI-appropriate implementations for printf/scanf families and fortify `_chk` variants.

**Important symbols/configuration**
- Gate: `_STDIO_H` required; direct include is forbidden.
- Core redirect macros: `__LDBL_REDIR_DECL`, `__LDBL_REDIR1_DECL`, `__LDBL_REDIR2_DECL`.
- ABI/feature switches:
  - `__LDBL_COMPAT`
  - `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI == 1`
  - `__GLIBC_USE (DEPRECATED_SCANF)`
  - `__GLIBC_USE (C23_STRTOL)`
  - `__USE_ISOC99`, `__USE_UNIX98`, `__USE_XOPEN2K8`, `__USE_GNU`
  - `__USE_FORTIFY_LEVEL`, `__fortify_function`

**Dependencies**
- Depends on redirect macro definitions and feature-test macro plumbing from glibc headers included via `<stdio.h>`.
- Tied to internal symbol namespaces like `__isoc99_*`, `__isoc23_*`, `*ieee128`, and `__nldbl_*`.

**Integration role**
- Sits between public stdio declarations and internal symbol-versioned implementations.
- Keeps source-level API stable while selecting ABI- and standards-specific targets.

**Risks**
- Mis-set feature/ABI macros can produce wrong symbol bindings at compile/link time.
- Hard `#error` paths enforce invariants; build failures are expected when inclusion/ABI assumptions are violated.
- Error text says `bits/stdlib-ldbl.h` in this stdio file (likely copy/paste), which can mislead debugging.
- Repeated `asprintf` redirection declarations may be intentional macro layering, but it is a maintenance footgun.

**Study notes**
- Trace where `__LDBL_REDIR*` are defined to understand whether declarations become aliases, asm renames, or redirects.
- Compare generated declarations under different macro sets (`C23_STRTOL`, deprecated scanf toggle, float128 ABI mode).

---

## FILE: `sources/base-system/glibc/libio/bits/stdio.h`

**Purpose**
- Provides stdio inline wrappers and small-size unlocked I/O optimization macros when extern inlines/GNU optimize modes are enabled.

**Important symbols/configuration**
- `__STDIO_INLINE` resolves to `inline` or `__extern_inline`.
- `__USE_EXTERN_INLINES` enables inline functions such as:
  - `vprintf`, `getchar`, `putchar`
  - unlocked variants (`getc_unlocked`, `putc_unlocked`, etc.)
  - GNU `getline` inline via `__getdelim`
  - misc `feof_unlocked`, `ferror_unlocked`
- GCC optimization macro overrides for `fread_unlocked` / `fwrite_unlocked` when:
  - `__USE_MISC && __GNUC__ && __OPTIMIZE__ && !__cplusplus`
  - constant small transfer (`size*n <= 8`) uses byte loop fast path.

**Dependencies**
- Relies on stdio core functions/macros: `vfprintf`, `getc`, `putc`, `stdout`, `stdin`.
- Uses internal unlocked bodies: `__getc_unlocked_body`, `__putc_unlocked_body`, `__feof_unlocked_body`, `__ferror_unlocked_body`.
- Requires feature-test macro definitions from glibc headers.

**Integration role**
- Compile-time performance layer for common stdio calls.
- Avoids function-call overhead and leverages constant-propagation opportunities for tiny I/O operations.

**Risks**
- Macro-based optimizations can complicate debugging and side-effect reasoning.
- Only some language/compiler modes get optimized behavior; C++ path differs.
- Unlocked APIs are thread-safety-sensitive; misuse can cause races in multithreaded code.

**Study notes**
- Verify generated code paths with and without `__OPTIMIZE__` and `__USE_EXTERN_INLINES`.
- Examine how these inlines interact with fortify overrides in `bits/stdio2.h`.

---

## FILE: `sources/base-system/glibc/libio/bits/stdio2-decl.h`

**Purpose**
- Declares fortify-check helper functions and aliases used by checked stdio wrappers (declarations only).

**Important symbols/configuration**
- `_STDIO_H` include guard enforcement.
- Declares checked backends:
  - `__sprintf_chk`, `__vsprintf_chk`, `__snprintf_chk`, `__vsnprintf_chk`
  - level>1: `__fprintf_chk`, `__printf_chk`, `__vfprintf_chk`, `__vprintf_chk`, optional `dprintf`/GNU variants
- Checked fgets/fread families:
  - aliases (`__fgets_alias`, `__fread_alias`, unlocked aliases)
  - warn entry points (`*_chk_warn`)
  - enforcing entry points (`*_chk`)
- Uses attributes for diagnostics/contracts:
  - `__attr_access`, `__warnattr`, `__nonnull`, `__wur`, format attributes, `__THROW`.

**Dependencies**
- Depends on fortify infrastructure macros (`__REDIRECT`, `__REDIRECT_FORTIFY`, feature-test macros, fortify level macros).
- Requires `FILE`, `size_t`, `__gnuc_va_list`, and `struct obstack` types from included headers.

**Integration role**
- ABI contract surface for `bits/stdio2.h` inline wrappers and builtin-based checks.
- Central declaration point that ties compiler diagnostics, runtime checks, and redirected symbols.

**Risks**
- Attribute mismatches or signature drift would degrade diagnostics or break wrappers.
- Deprecated `gets` handling remains present behind feature gates; legacy usage risk persists.

**Study notes**
- Map each declared `*_chk` symbol to its call sites in `bits/stdio2.h`.
- Inspect how `__warnattr` paths differ from hard-check paths at various fortify levels.

---

## FILE: `sources/base-system/glibc/libio/bits/stdio2.h`

**Purpose**
- Implements fortify wrappers/macros for stdio functions, selecting checked builtins or `*_chk` functions based on object-size knowledge and feature level.

**Important symbols/configuration**
- Front-end strategy branches:
  - `__va_arg_pack` (GCC varargs pack path)
  - `__fortify_use_clang` (clang overloadable fallback path)
  - non-C++ macro substitution fallback
- Wraps `sprintf`/`snprintf`/`printf` families, plus `dprintf` and GNU `asprintf`/`obstack_printf` at higher fortify levels.
- Buffer-read wrappers:
  - `fgets`, `fread`, `fgets_unlocked`, `fread_unlocked`
  - decision helpers: `__glibc_objsize`, `__glibc_objsize0`, `__glibc_safe_or_unknown_len`, `__glibc_unsafe_len`
  - warning helpers: `__fortify_clang_warning`, static bound checks.
- `__USE_FORTIFY_LEVEL > 1` enables additional checked formatted-output wrappers.

**Dependencies**
- Requires declarations from `bits/stdio2-decl.h` and fortify helper macros/types.
- Interacts with extern-inline behavior (`__USE_EXTERN_INLINES`) and unlocked I/O primitives.

**Integration role**
- Primary compile-time hardening layer for stdio in fortified builds.
- Balances safety, compatibility (GCC/clang/C/C++), and performance (safe fast paths, especially for small `fread_unlocked` cases).

**Risks**
- Macro/overload complexity can cause subtle compiler-mode differences.
- Safety depends on accurate object-size inference; unknown sizes fall back to less strict paths.
- Mixed inline/macro behavior across toolchains can lead to non-obvious diagnostics and codegen differences.

**Study notes**
- Test matrix should include GCC vs clang, C vs C++, fortify levels 0/1/2/3, and extern-inlines on/off.
- For `fread(_unlocked)`/`fgets(_unlocked)`, verify when alias/warn/chk branches are chosen and confirm emitted warnings.

