### `sources/multimedia/pipewire/include/valgrind/valgrind.h` (chunk `00001/00002`)

**Purpose**
- Core Valgrind client header for embedding Valgrind-aware requests directly in C/C++ code.
- Provides two major capabilities:
1. Client requests (`VALGRIND_DO_CLIENT_REQUEST_*`) that become fast no-ops outside Valgrind.
2. Function-wrapping call machinery (`CALL_FN_*`) that forces “no-redirection” calls to original functions from wrappers.

**Important symbols/configuration**
- Version gates:
  - `__VALGRIND_MAJOR__ 3`
  - `__VALGRIND_MINOR__ 15`
- Platform detection macros: `PLAT_*` for Darwin/Windows/Linux/Solaris across x86, amd64, ppc32/64, arm/arm64, s390x, mips32/64.
- Fallback behavior:
  - If platform is unsupported, header force-defines `NVALGRIND=1` (unless already set), disabling magic inline sequences.
- Request API:
  - `VALGRIND_DO_CLIENT_REQUEST_EXPR`
  - `VALGRIND_DO_CLIENT_REQUEST`
  - `VALGRIND_DO_CLIENT_REQUEST_STMT`
- Wrapping/replacement naming helpers:
  - `I_WRAP_SONAME_FNNAME_ZU/ZZ`
  - `I_REPLACE_SONAME_FNNAME_ZU/ZZ`
  - `VALGRIND_GET_ORIG_FN`
- Per-arch `OrigFn` structs (typically `nraddr`, plus `r2` on ppc64 variants).

**Dependencies and assumptions**
- Includes `<stdarg.h>`.
- Heavy dependence on compiler predefined macros and inline assembly dialects (GCC-style and MSVC x86 inline asm paths).
- ABI assumptions are explicit in comments/macros (for example `sizeof(unsigned long)==4` on x86/arm32, `==8` on amd64/arm64/ppc64).
- Requires precise register clobber declarations, stack alignment, and ABI-specific argument placement.

**Integration role in repo**
- This is vendored third-party infra header used by other Valgrind-facing headers/code paths (for example tool-specific request headers) to compile portable Valgrind annotations.
- Enables PipeWire (or dependencies) to keep one source path that works both under Valgrind and normal execution.

**Risks / sharp edges**
- Architecture/compiler fragility: incorrect platform macro detection can silently disable functionality via `NVALGRIND`.
- Maintainability risk: very large, repetitive asm macro matrix; easy to regress clobbers/stack handling.
- Unwind/debug fragility called out directly for amd64 (CFI/redzone complexity).
- Portability limits: explicit `#error Unsupported compiler` on unsupported Windows compiler paths.
- Type-width/cast sensitivity in request argument packing.

**Study notes**
- Read this file in layers:
1. Platform selection + `NVALGRIND` behavior.
2. Client request primitives (`*_REQUEST_*`, `VALGRIND_GET_NR_CONTEXT`, `VALGRIND_CALL_NOREDIR_*`).
3. Wrapper call families (`CALL_FN_W_*`, `CALL_FN_v_*`) and per-ABI calling convention handling.
- This chunk is partial and ends mid-`arm64` `CALL_FN_W_8W`; remaining macro families and any trailing utilities are in chunk `00002/00002`.
