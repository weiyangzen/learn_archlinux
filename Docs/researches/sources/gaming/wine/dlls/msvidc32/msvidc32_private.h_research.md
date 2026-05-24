# Research: sources/gaming/wine/dlls/msvidc32/msvidc32_private.h

Source group: `group-019192-c7bf63067fd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msvidc32/Makefile.in`
- **Purpose**: Build recipe for Wine’s `msvidc32.dll` (MS Video 1 codec driver).
- **Important symbols/config**:
  - `MODULE = msvidc32.dll`
  - `IMPORTS = user32` (links against `user32`)
  - `SOURCES = msvidc32.rc msvideo1.c`
- **Dependencies**: Wine build system conventions; runtime dependency on `user32`.
- **Integration role**: Declares the DLL artifact and compilation units used by Video for Windows codec dispatch (`DriverProc`) and resources.
- **Risks**: Minimal, but import/module mismatches would break load/link at runtime.
- **Study notes**: Start here to confirm what is actually compiled and which resource/script files are part of the binary.

### `sources/gaming/wine/dlls/msvidc32/msvidc32.rc`
- **Purpose**: Resource script providing codec metadata strings.
- **Important symbols/config**:
  - Includes `msvidc32_private.h` for IDs.
  - `LANGUAGE LANG_ENGLISH, SUBLANG_DEFAULT`
  - `IDS_NAME`: `MS-CRAM`
  - `IDS_DESCRIPTION`: `Wine Video 1 video codec`
  - `#pragma makedep po` for translation tooling.
- **Dependencies**: Resource compiler, private header IDs, Wine localization pipeline.
- **Integration role**: Strings are loaded by `CRAM_GetInfo()` via `LoadStringW` to fill `ICINFO`.
- **Risks**: ID mismatch with header breaks displayed codec metadata; localization coverage is currently English-default only.
- **Study notes**: Cross-check string IDs with `CRAM_GetInfo()` calls.

### `sources/gaming/wine/dlls/msvidc32/msvidc32.spec`
- **Purpose**: Wine export specification for DLL entrypoints.
- **Important symbols/config**:
  - Exports private stdcall `DriverProc(...)` mapped to `CRAM_DriverProc`.
- **Dependencies**: Wine spec loader and Win32 VFW driver ABI expectations.
- **Integration role**: Connects external codec-driver message dispatch to internal implementation.
- **Risks**: Signature/export mismatch would make codec inaccessible or unstable when invoked by VFW.
- **Study notes**: Validate this against `CRAM_DriverProc` prototype and message handling coverage.

### `sources/gaming/wine/dlls/msvidc32/msvidc32_private.h`
- **Purpose**: Local private header for resource IDs and common include.
- **Important symbols/config**:
  - Include guard `__MSVIDC32_PRIVATE_H`
  - `#include <windef.h>`
  - `IDS_NAME 100`, `IDS_DESCRIPTION 101`
- **Dependencies**: Used by both `.rc` and C source for consistent resource lookup.
- **Integration role**: Keeps resource identifiers synchronized across compile domains.
- **Risks**: Changing numeric IDs without updating resources/code causes wrong or missing strings.
- **Study notes**: Small but critical contract file between resource and code.

### `sources/gaming/wine/dlls/msvidc32/msvideo1.c`
- **Purpose**: Core Microsoft Video-1 (`CRAM`/`MSVC`/`WHAM`) decoder and VFW driver message handler for Wine’s `msvidc32`.
- **Important symbols/config**:
  - FourCC constants: `CRAM_MAGIC`, `MSVC_MAGIC`, `WHAM_MAGIC`.
  - `Msvideo1Context { dwMagic, depth }` for per-open-instance state.
  - Decoders: `msvideo1_decode_8bit`, `msvideo1_decode_16bit` (4x4 block decode, skip codes, 1/2/8-color modes).
  - Safety macro: `CHECK_STREAM_PTR(n)` bounds-checks compressed stream reads.
  - Format negotiation: `CRAM_DecompressQuery`, `CRAM_DecompressGetFormat`, `CRAM_DecompressBegin`.
  - Decode paths: `CRAM_Decompress`, `CRAM_DecompressEx`.
  - Optional depth conversion: `convert_depth` (implemented only 16->24).
  - VFW entrypoint: `CRAM_DriverProc` dispatching `DRV_*` and `ICM_*`.
  - `DllMain` caches module handle for string loading.
- **Dependencies**:
  - Win32/VFW headers: `vfw.h`, `mmsystem.h`, `wingdi.h`, etc.
  - Heap/string APIs: `HeapAlloc/HeapFree`, `LoadStringW`.
  - Wine debug/logging macros.
- **Integration role**:
  - Acts as a Video for Windows installable codec driver, opened via `DRV_OPEN`, queried by apps/frameworks, and used for frame decompression.
  - Supplies driver metadata to `msvfw32` via `ICM_GETINFO`.
- **Risks**:
  - `CHECK_STREAM_PTR` returns `void`; decode errors do not propagate strongly to caller (decode may terminate silently, yet overall call returns `ICERR_OK`).
  - Only limited conversion path (16->24); other depth conversions emit `FIXME` and may produce incomplete interoperability.
  - Several messages are stubbed/unimplemented (`ICM_DECOMPRESSEX_QUERY`, palette handling, compression path), limiting feature completeness.
  - Assumes width/height block handling (`/4`, bit-masking dimensions) that may truncate odd sizes; behavior depends on negotiated format.
- **Study notes**:
  - Follow runtime flow: `DRV_OPEN` -> `ICM_DECOMPRESS_QUERY` -> `BEGIN` -> `DECOMPRESS/DECOMPRESSEX`.
  - Verify how bottom-up/top-down bitmap orientation is expected; block row logic is conditionally altered from original.
  - Compare with upstream FFmpeg MS Video-1 logic if validating bitstream correctness.

