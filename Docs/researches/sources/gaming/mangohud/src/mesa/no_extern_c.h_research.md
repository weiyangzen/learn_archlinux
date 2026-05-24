# Research: sources/gaming/mangohud/src/mesa/no_extern_c.h

Source group: `group-017906-4b15f7b20fc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/mangohud/src/mesa/c11_compat.h`

- **Purpose**: Minimal C11 compatibility shim. If compiling as pre-C11 C, it maps `static_assert` to `_Static_assert`.
- **Important symbols/config**:
  - Include guard: `_C11_COMPAT_H_`
  - Branching on `__cplusplus` and `__STDC_VERSION__ >= 201112L`
  - Fallback define: `#define static_assert _Static_assert` (only when not already defined)
- **Dependencies**:
  - Includes `no_extern_c.h` first (safety check helper for C++/`extern "C"` include misuse).
- **Integration role**:
  - Lets shared Mesa/MangoHud code use `static_assert` consistently across mixed compiler/language modes.
- **Risks**:
  - Assumes `_Static_assert` exists on targeted “pre-C11” compiler path where this macro might still be used.
  - Macro-level compatibility can hide true language-mode misconfiguration.
- **Study notes**:
  - This file intentionally does very little; it complements broader legacy support in `c99_compat.h`.

## `sources/gaming/mangohud/src/mesa/c99_compat.h`

- **Purpose**: Broad portability layer for C99-era features and build capability flags across GCC/MSVC/Intel/Watcom and scons-driven builds.
- **Important symbols/config**:
  - Include guard: `_C99_COMPAT_H_`
  - MSVC gating: errors for `_MSC_VER < 1900` (VS 2015+ required)
  - Keyword shims: `inline`, `restrict`
  - Function name shim: `__func__`
  - MSVC CRT interaction: includes `<crtdefs.h>`, undefines/redefines `_CRTRESTRICT`
  - `HAVE_SCONS` fallback block defines many `HAVE_*` feature macros (`HAVE_PTHREAD`, builtins, function attributes, etc.)
- **Dependencies**:
  - Includes `no_extern_c.h`
  - Optional dependency on `<crtdefs.h>` for MSVC
  - Consumes predefined compiler macros: `__GNUC__`, `_MSC_VER`, `__STDC_VERSION__`, etc.
- **Integration role**:
  - Centralizes compiler/language portability so downstream Mesa code can use near-C99 idioms and feature flags without per-file `#ifdef` sprawl.
  - Provides scons fallback feature detection when auto-detection is unavailable.
- **Risks**:
  - Global macro redefinitions (`inline`, `restrict`, `__func__`) can conflict with system headers or third-party code.
  - `HAVE_SCONS` hardcoded capabilities may drift from real toolchain support (false positives/negatives).
  - `_CRTRESTRICT` override is a pragmatic workaround; may affect expectations in MSVC CRT declarations.
  - Legacy compiler heuristics are brittle over time.
- **Study notes**:
  - Read as “policy header”: it encodes minimum compiler assumptions and portability tradeoffs for old build paths.
  - The comments explicitly acknowledge imperfect `restrict` semantics vs project aliasing behavior.

## `sources/gaming/mangohud/src/mesa/no_extern_c.h`

- **Purpose**: Guardrail header documenting and surfacing non-portable include patterns inside `extern "C"`.
- **Important symbols/config**:
  - In C++ only: `template<class T> class _IncludeInsideExternCNotPortable;`
- **Dependencies**:
  - None beyond `__cplusplus` macro.
- **Integration role**:
  - Intended to be included early by compatibility headers so problematic include contexts become visible during C++ compilation.
- **Risks**:
  - Subtle: it does not actively error by itself here; effectiveness depends on how/where included and how diagnostics are triggered downstream.
- **Study notes**:
  - Core takeaway: wrapping arbitrary headers in `extern "C"` is treated as non-portable because nested/system headers may contain C++ constructs.

