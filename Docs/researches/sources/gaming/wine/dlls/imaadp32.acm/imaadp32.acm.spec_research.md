# Research: sources/gaming/wine/dlls/imaadp32.acm/imaadp32.acm.spec

Source group: `group-018904-effba67ac66c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/wine/dlls/imaadp32.acm/Makefile.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/imaadp32.acm/Makefile.in)
- **Purpose**: Build definition for the Wine ACM codec module `imaadp32.acm`.
- **Important symbols/config**:  
  - `MODULE = imaadp32.acm` declares the produced driver binary.  
  - `IMPORTS = winmm user32` links multimedia and UI/driver-message dependencies.  
  - `SOURCES = imaadp32.c` shows all logic is concentrated in one implementation file.
- **Dependencies**: Wine build system + imported Win32 subsystems (`winmm`, `user32`).
- **Integration role**: Registers this codec as a Wine DLL/ACM driver unit in the DLL build graph.
- **Risks**: Minimal here; any missing import or renamed source breaks module build/load.
- **Study notes**: Useful as entrypoint for understanding module boundaries and external linkage expectations.

### [sources/gaming/wine/dlls/imaadp32.acm/imaadp32.acm.spec](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/imaadp32.acm/imaadp32.acm.spec)
- **Purpose**: Export map for the ACM driver entrypoint.
- **Important symbols/config**:  
  - Exports `DriverProc` as private stdcall: `ADPCM_DriverProc(long,long,long,long,long)`.
- **Dependencies**: Wine spec loader + WinMM/ACM driver manager calling convention.
- **Integration role**: Connects external driver message dispatch to internal `ADPCM_DriverProc`.
- **Risks**: Signature/calling-convention mismatch would cause runtime dispatch failures.
- **Study notes**: Confirms this module is message-driven through classic `DriverProc` rather than direct API exports.

### [sources/gaming/wine/dlls/imaadp32.acm/imaadp32.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/imaadp32.acm/imaadp32.c)
- **Purpose**: Full Wine ACM codec implementation for Microsoft IMA ADPCM encode/decode and ACM driver negotiation.
- **Important symbols/config**:
  - `AcmAdpcmData`: per-stream state (`convert` function pointer, step indices).
  - `PCM_Formats` / `ADPCM_Formats`: supported “standard” format matrices (mono/stereo, rates 8k/11.025k/22.05k/44.1k, PCM 8/16-bit, ADPCM 4-bit).
  - `ADPCM_GetFormatIndex`: central format validator/mapper, including lenient fallback checks for non-table-but-compatible formats.
  - `init_wfx_ima_adpcm`: computes ADPCM block parameters (`nBlockAlign`, `wSamplesPerBlock`, `nAvgBytesPerSec`).
  - Core codec math tables: `IMA_StepTable`, `IMA_IndexTable`; helpers `process_nibble`/`generate_nibble`.
  - Conversion kernels:
    - ADPCM->PCM: `cvtSSima16K` (stereo16), `cvtMMimaK` (mono 8/16).
    - PCM->ADPCM: `cvtSS16imaK` (stereo16), `cvtMM16imaK` (mono16).
  - ACM control plane: `ADPCM_DriverDetails`, `ADPCM_FormatTagDetails`, `ADPCM_FormatDetails`, `ADPCM_FormatSuggest`, `ADPCM_StreamOpen/Close/Size/Convert`, and top-level `ADPCM_DriverProc`.
- **Dependencies**:
  - Win32 multimedia/ACM headers: `mmsystem.h`, `mmreg.h`, `msacm.h`, `msacmdrv.h`.
  - Wine runtime/debug infra: `wine/debug.h`, heap APIs, driver default proc.
  - Message-driven ACM contract (`ACMDM_*`, `DRV_*`).
- **Integration role**:
  - Acts as a software codec driver in Wine’s ACM stack.
  - Handles capability queries, format enumeration/suggestion, stream lifecycle, and buffer-size estimation.
  - Performs block-based transform between PCM and IMA ADPCM during `ACMDM_STREAM_CONVERT`.
- **Risks / limitations**:
  - Explicitly unsupported paths: PCM->PCM pass-through not implemented; ADPCM->PCM stereo 8-bit unsupported; no async stream mode.
  - Stateful encoding caveat in mono encoder (`cvtMM16imaK`) has a `FIXME` about previous-block sample continuity.
  - `ADPCM_StreamSize` relies on block rounding; callers must expect rounded-up destination sizes.
  - Validation logic is strict on sample-rate/channel matching (no resampling or channel remix), so integration must do pre/post transforms elsewhere.
- **Study notes**:
  - Good file to learn old ACM driver architecture: message dispatch first, codec math second.
  - Conversion is block-aligned and format-driven; understanding `wSamplesPerBlock` and `nBlockAlign` is key.
  - Debug channel `adpcm` and `TRACE/FIXME/WARN` calls reveal intended but unimplemented behaviors.

