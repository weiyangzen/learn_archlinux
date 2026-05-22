# Research: sources/base-system/bash/lib/intl/export.h
- Purpose: Defines shared-library export visibility macro for libintl symbols.
- Important symbols/config: `LIBINTL_DLL_EXPORTED` uses GCC visibility, MSVC `__declspec(dllexport)`, or empty fallback.
- Dependencies: Configure substitutions `@HAVE_VISIBILITY@` and `BUILDING_LIBINTL`.
- Integration role: Injected into generated headers to control ABI symbol export/import behavior.
- Risks: Wrong configuration can hide required API symbols or over-export internals.
- Study notes: Tiny but ABI-critical in shared builds.
