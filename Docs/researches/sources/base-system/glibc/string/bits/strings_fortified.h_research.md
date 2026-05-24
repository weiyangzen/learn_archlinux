# Research: sources/base-system/glibc/string/bits/strings_fortified.h

Source group: `group-002609-c9f882eec8c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/string/bits/endian.h`

- **Purpose**: Defines canonical endianness constants and per-target byte-order macros used by string/memory-related internals in glibc.
- **Important symbols/config**: `__LITTLE_ENDIAN`, `__BIG_ENDIAN`, `__PDP_ENDIAN`; imports target value of `__BYTE_ORDER` from `<bits/endianness.h>`; sets fallback `__FLOAT_WORD_ORDER` to `__BYTE_ORDER`; defines `__LONG_LONG_PAIR(HI, LO)` layout helper based on byte order.
- **Dependencies**: Hard dependency on `<bits/endianness.h>` (architecture-specific); relies on preprocessor evaluation of `__BYTE_ORDER`.
- **Integration role**: Low-level ABI/config glue so higher-level headers/functions can compile architecture-correct data layout logic without repeating per-arch checks.
- **Risks**: Incorrect or mismatched `__BYTE_ORDER` from arch headers would silently corrupt assumptions in multi-word layout and related operations; PDP-endian constant exists but no explicit branch for `__LONG_LONG_PAIR`.
- **Study notes**: Track this together with the platform-specific `bits/endianness.h`; verify where `__LONG_LONG_PAIR` is consumed to understand practical impact.

## `sources/base-system/glibc/string/bits/string_fortified.h`

- **Purpose**: Provides fortified inline wrappers for `string.h` APIs so calls route to checked builtins or `_chk` functions using compile-time/runtime object-size information.
- **Important symbols/config**: Include guard `_BITS_STRING_FORTIFIED_H`; hard include policy via `_STRING_H` check; wrappers for `memcpy`, `memmove`, `mempcpy`, `memset`, `memset_explicit`, `explicit_bzero`, `strcpy`, `stpcpy`, `strncpy`, `stpncpy`, `strcat`, `strncat`, `strlcpy`, `strlcat`; uses `__fortify_function`, `__NTH`, `__glibc_objsize/__glibc_objsize0`, `__bos`, `__builtin___*chk`, `__REDIRECT_NTH`; feature gates `__USE_GNU`, `__USE_MISC`, `__USE_XOPEN2K8`, `__GLIBC_USE(ISOC23)`, compiler gates `__GNUC_PREREQ` / `__glibc_clang_prereq`.
- **Dependencies**: Depends on glibc fortify macro infrastructure and compiler builtins; conditionally includes `<bits/strings_fortified.h>`; relies on external `_chk` entry points (`__memset_explicit_chk`, `__explicit_bzero_chk`, `__strlcpy_chk`, `__strlcat_chk`, fallback `__stpncpy_chk` path).
- **Integration role**: Core hardening layer between user-facing `string.h` calls and libc implementations; central to `_FORTIFY_SOURCE` behavior and compile-time diagnostics on overflow-prone usage.
- **Risks**: Behavior varies by feature macros and compiler capability, so portability/debuggability can differ across toolchains; fallback branches (`stpncpy`, `strl*`) have subtle constant-expression logic and can be misread; incorrect object-size inference may reduce protection or trigger false positives.
- **Study notes**: Read alongside `string.h` inclusion flow and fortify macro definitions to map when wrappers are active; compare builtin-only vs alias+`_chk` fallback branches for performance and diagnostics tradeoffs.

## `sources/base-system/glibc/string/bits/strings_fortified.h`

- **Purpose**: Adds fortify wrappers for legacy `strings.h` functions `bcopy` and `bzero`.
- **Important symbols/config**: Guard `__STRINGS_FORTIFIED`; `bcopy` wrapper uses `__builtin___memmove_chk`; `bzero` wrapper uses `__builtin___memset_chk` with zero fill; both use `__glibc_objsize0(__dest)`.
- **Dependencies**: Requires fortify support macros/builtins defined by surrounding glibc headers; included from `bits/string_fortified.h` under `__USE_MISC`.
- **Integration role**: Extends the same hardening model to BSD-origin compatibility APIs so unsafe legacy calls still get bounds checks when fortify is enabled.
- **Risks**: Only destination bounds are checked; source validity/overlap semantics still follow underlying primitive behavior; users may assume stronger guarantees than provided.
- **Study notes**: Treat as compatibility hardening shim; useful for auditing old codepaths that still use `bcopy`/`bzero` under misc feature sets.

