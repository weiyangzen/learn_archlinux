# Research: sources/gaming/wine/dlls/avifile.dll16/avifile.dll16.spec

Source group: `group-018493-00ab190ce689`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/avifile.dll16/Makefile.in`
- **Purpose**: Build config for Wine’s 16-bit `avifile` wrapper DLL.
- **Key configuration**:
  - `MODULE = avifile.dll16`
  - `IMPORTS = avifil32` (links against 32-bit AVIFILE implementation)
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,avifil32.dll` (16-bit build + associates this as an auxiliary module to `avifil32.dll`)
  - `SOURCES = main.c` (single implementation unit)
- **Dependencies**: Wine build system and the `avifil32` module at link/runtime.
- **Integration role**: Declares this DLL as a thin 16-bit compatibility layer over 32-bit Video-for-Windows APIs.
- **Risks**: Tight coupling to `avifil32` ABI/exports; if upstream 32-bit behavior changes, wrapper correctness depends on matching assumptions.
- **Study notes**: The `--main-module` flag is the important clue that this is not a standalone feature DLL, but a compatibility front-end.

### `sources/gaming/wine/dlls/avifile.dll16/avifile.dll16.spec`
- **Purpose**: Export table/ABI contract for Win16 callers into `avifile.dll16`.
- **Important symbols**:
  - COM-like GUID variables exported by ordinal (`_IID_IAVIStream`, `_IID_IAVIFile`, `_IID_IAVIEditStream`, `_IID_IGetFrame`, `_CLSID_AVISimpleUnMarshal`).
  - Core API ordinals mapped to ANSI 32-bit entrypoints (`AVIFileOpenA`, `AVIStreamOpenFromFileA`, etc.).
  - 16-bit-specific wrappers mapped to local code: `AVIStreamGetFrameOpen16` (112), `AVIStreamGetFrame16` (110), `AVIStreamGetFrameClose16` (111), `AVIFileCreateStream16` (144), `AVIStreamInfo16` (162).
- **Stub coverage**: Many ordinals are explicitly `stub` (class object/unload, save/edit/clipboard/streaming helpers), so surface area is intentionally partial.
- **Dependencies**: Requires matching implementations in `main.c` for wrapped ordinals and in `avifil32` for forwarded behavior.
- **Integration role**: Defines how legacy 16-bit apps bind by ordinal/calling convention (`pascal`) while internally using 32-bit pointers and backend objects.
- **Risks**:
  - Large unimplemented stub set can break apps expecting full AVIFILE16 behavior.
  - Commented pointer model (`long` used for interface pointers) is compatibility-sensitive and assumes callers never dereference interface pointers directly.
- **Study notes**: This file is the compatibility map; first pass for troubleshooting should compare app-called ordinals against stubbed/non-stubbed entries.

### `sources/gaming/wine/dlls/avifile.dll16/main.c`
- **Purpose**: Implement Win16-to-Win32 adaptation logic for selected AVIFILE APIs.
- **Important symbols/structures**:
  - `AVISTREAMINFO16`: local Win16-form struct mirror used for marshaling.
  - `frame_wrapper16`: stores backend `PGETFRAME`, linear pointer metadata, selector info.
  - `alloc_segptr_frame` / `free_segptr_frame`: selector management to expose frame buffers as Win16 `SEGPTR`.
  - Exported wrappers: `AVIStreamGetFrameOpen16`, `AVIStreamGetFrame16`, `AVIStreamGetFrameClose16`, `AVIFileCreateStream16`, `AVIStreamInfo16`.
- **Dependencies**:
  - Win16 selector/memory APIs (`AllocSelectorArray16`, `FreeSelector16`, `SetSelectorBase`, `SetSelectorLimit16`, `MAKESEGPTR`).
  - VFW APIs from `vfw.h` (`AVIStreamGetFrame*`, `AVIFileCreateStreamA`, `AVIStreamInfoA`).
  - Heap APIs (`HeapAlloc`, `HeapFree`).
- **Integration role**:
  - Converts 32-bit frame pointers into segment:offset memory visible to Win16 callers.
  - Marshals `AVISTREAMINFO16` <-> `AVISTREAMINFOA` fields for create/info paths.
  - Provides concrete implementations for the ordinals declared in the `.spec`.
- **Risks**:
  - Uses `strcpy` for `szName` copies in both directions; relies on proper NUL termination and matching buffer expectations.
  - Selector lifecycle correctness is critical; leaks/corruption possible if allocation/free paths diverge.
  - Frame-size mapping logic depends on `biSize + biSizeImage` being valid/sane.
- **Study notes**:
  - This is a targeted wrapper, not a full AVIFILE16 reimplementation.
  - Debugging memory faults in legacy apps should start around `alloc_segptr_frame` and wrapper object lifetime (`Open16`/`Close16`).

