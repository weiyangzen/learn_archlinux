# Research: sources/gaming/wine/dlls/msnet32/msnet_main.c

Source group: `group-019117-d327b01643b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msnet32/Makefile.in`

- **Purpose**: Build definition for Wine’s `msnet32.dll` module.
- **Important symbols/config**:
  - `MODULE = msnet32.dll` declares the output DLL identity.
  - `EXTRADLLFLAGS = -Wb,--prefer-native` tells Wine loader/builder to prefer the native Windows DLL when available.
  - `SOURCES = msnet_main.c` means the implementation surface is intentionally minimal.
- **Dependencies**: Wine build system (`Makefile.in` conventions, Wine build tools) and one C translation unit.
- **Integration role**: Registers this DLL as a compatibility shim in Wine; strongly indicates fallback/placeholder behavior rather than a full reimplementation.
- **Risks**:
  - `--prefer-native` can create environment-dependent behavior (works differently depending on whether native `msnet32.dll` exists).
  - Extremely small source set implies weak built-in functionality.
- **Study notes**:
  - Compare with other Wine networking legacy DLL stubs to see intended compatibility strategy.
  - Track call sites that rely on builtin vs native resolution.

## FILE: `sources/gaming/wine/dlls/msnet32/msnet32.spec`

- **Purpose**: Export table contract for `msnet32.dll` (ordinal-based API surface).
- **Important symbols/config**:
  - Ordinals `1..96` are declared.
  - Nearly all are `stub @` (unimplemented placeholders).
  - Only ordinal `57` is bound: `stdcall @(long long ptr long ptr) MSNET32_57`.
- **Dependencies**: Wine spec-file mechanism for generating PE exports and call thunks.
- **Integration role**: Lets binaries load/link against expected ordinals while providing almost no functional behavior.
- **Risks**:
  - Most API entry points will fail at runtime if called.
  - Ordinal-only exports reduce readability/maintainability without external API mapping docs.
  - Calling convention/signature mismatch risk is concentrated on ordinal `57`; others remain unresolved stubs.
- **Study notes**:
  - Useful next step is mapping ordinals to known native MSNET32 APIs from historical docs/symbol dumps.
  - Confirm whether any app in tree actually invokes ordinals besides `57`.

## FILE: `sources/gaming/wine/dlls/msnet32/msnet_main.c`

- **Purpose**: Minimal implementation file for builtin `msnet32.dll`.
- **Important symbols/config**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(msnet)` defines logging channel.
  - `LONG WINAPI MSNET32_57(LONG a1, LONG a2, LPVOID a3, LONG a4, LPVOID a5)` is the only implemented export target.
  - Function logs `FIXME(...): stub` and returns `-1` (explicit failure).
- **Dependencies**:
  - Windows/Wine headers: `windef.h`, `winbase.h`.
  - Wine debug infrastructure: `wine/debug.h`.
- **Integration role**: Serves as a deliberate stub endpoint for ordinal 57 so programs can proceed past load/link, then receive deterministic failure if invoked.
- **Risks**:
  - Guaranteed functional gap for any code path needing real MS Network API behavior.
  - Repeated stub calls can generate noisy logs (`FIXME`) and obscure higher-value diagnostics.
- **Study notes**:
  - Determine expected success/failure codes for native ordinal 57 to improve compatibility semantics.
  - If implementing, start by naming parameters semantically and tracing actual callers to infer required behavior.

