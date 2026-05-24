# Research: sources/gaming/wine/dlls/msg711.acm/Makefile.in

Source group: `group-019074-72824497a376`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msg711.acm/Makefile.in`
- **Purpose:** Build definition for Wine ACM codec module `msg711.acm`.
- **Important config/symbols:**  
  - `MODULE = msg711.acm` names the produced driver module.  
  - `IMPORTS = winmm user32` links multimedia driver APIs (`winmm`) and UI helper usage (`user32`, used by `MessageBoxA` in configure path).  
  - `SOURCES = msg711.c` means all runtime behavior is in a single C source.
- **Dependencies:** Wine build system + imported Win32 DLL interfaces.
- **Integration role:** Registers this codec as a standalone ACM driver binary in Wine’s `dlls` tree.
- **Risks:** Single-source module; any regression in `msg711.c` affects all codec behavior.
- **Study notes:** Good entry point to map binary name to exported driver proc in `.spec`.

## `sources/gaming/wine/dlls/msg711.acm/msg711.acm.spec`
- **Purpose:** Export table for the module.
- **Important config/symbols:**  
  - `@ stdcall -private DriverProc(...) G711_DriverProc` exports `DriverProc` ABI entry and maps it to `G711_DriverProc`.
- **Dependencies:** ACM/driver manager expects `DriverProc` message dispatcher signature.
- **Integration role:** This is the module’s callable boundary from WinMM/ACM infrastructure.
- **Risks:** Marked `-private`; relies on internal loader conventions. Signature mismatch would break message dispatch.
- **Study notes:** Confirms that all functionality fans in through one message switch in `G711_DriverProc`.

## `sources/gaming/wine/dlls/msg711.acm/msg711.c`
- **Purpose:** Full ACM codec driver for G.711 A-law and μ-law encode/decode, plus A-law↔μ-law conversion and format negotiation.
- **Important symbols/configuration:**
  - Driver lifecycle/message entry: `G711_DriverProc`, `G711_drvOpen`, `G711_drvClose`.
  - Format capability tables: `PCM_Formats`, `ALaw_Formats`, `ULaw_Formats`; validator `G711_GetFormatIndex`.
  - Stream state: `AcmG711Data` with function pointer `convert`.
  - Conversion core: `linear2alaw`, `linear2ulaw`, `alaw2linear`, `ulaw2linear`, `alaw2ulaw`, `ulaw2alaw`.
  - Fast decode LUTs: `_a2l`, `_u2l` (enabled unless `NO_FASTDECODE`).
  - ACM handlers: `G711_DriverDetails`, `G711_FormatTagDetails`, `G711_FormatDetails`, `G711_FormatSuggest`, `G711_StreamOpen/Close/Size/Convert`.
- **Dependencies:**
  - Win32/Wine multimedia headers: `mmsystem.h`, `mmreg.h`, `msacm.h`, `msacmdrv.h`.
  - Runtime APIs: `HeapAlloc/HeapFree`, `MultiByteToWideChar`, `MessageBoxA`, `DefDriverProc`.
  - Debug infra: `WINE_DEFAULT_DEBUG_CHANNEL(g711)`.
- **Integration role:**
  - Acts as an ACM codec driver, advertising 3 tags (PCM, A-law, μ-law).
  - Negotiates valid format tuples (channels/rate/bit depth limited to hardcoded sets).
  - Opens conversion streams by selecting one concrete conversion function; converts buffers synchronously.
- **Risks / edge cases:**
  - No resampling or channel remixing; strictly same sample rate/channels across src/dst for supported conversions.
  - PCM support is effectively 16-bit-only in conversion paths; 8-bit PCM entries are commented out.
  - `assert(!(ACM_STREAMOPENF_ASYNC))` enforces sync-only in debug; async behavior is not implemented.
  - `G711_FormatSuggest` computes `nAvgBytesPerSec` for A-law/μ-law using `pwfxSrc->nChannels` (not `pwfxDst->nChannels`), which can be inconsistent if caller explicitly suggests different destination channels.
  - PCM→PCM stream open is treated as unsupported (falls through to cleanup), so no passthrough mode.
- **Study notes:**
  - Code includes Sun G.711 reference logic with Wine-specific optimizations (LUT decode path).
  - Size math in `G711_StreamSize` is simple ratio-based (2:1, 1:2, 1:1) and aligns with selected conversions.
  - Useful follow-up checks: ACM format suggest correctness for channel override and behavior under nonstandard `fdwConvert` flags.

