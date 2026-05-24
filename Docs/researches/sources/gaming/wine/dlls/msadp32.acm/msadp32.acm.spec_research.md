# Research: sources/gaming/wine/dlls/msadp32.acm/msadp32.acm.spec

Source group: `group-019051-09718f9ff404`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msadp32.acm/Makefile.in`
- **Purpose**: Build definition for Wine’s `msadp32.acm` ACM codec module.
- **Important symbols/config**:
  - `MODULE = msadp32.acm`: names the produced codec driver binary.
  - `IMPORTS = winmm user32`: links against multimedia APIs (`winmm`) and UI/runtime driver interactions (`user32`).
  - `SOURCES = msadp32.c`: single translation unit contains all driver logic.
- **Dependencies**: Wine build system conventions (`Makefile.in`), plus imported Win32 DLL interfaces.
- **Integration role**: Registers this codec as a loadable Wine ACM driver module in the `dlls` tree.
- **Risks**:
  - Single-source layout means high coupling; any regression in `msadp32.c` impacts full module.
  - `user32` import exists partly for config dialog path (`DRV_CONFIGURE`), which can be surprising in headless contexts.
- **Study notes**:
  - Good entry point for build wiring; behavior lives entirely in `msadp32.c`.
  - Confirm whether both imports are still strictly required if future refactors remove UI calls.

## `sources/gaming/wine/dlls/msadp32.acm/msadp32.acm.spec`
- **Purpose**: Export table for the ACM driver interface.
- **Important symbols/config**:
  - Exports `DriverProc` as `ADPCM_DriverProc` with `stdcall` and `-private`.
  - Signature uses 5 `long`-sized params matching classic WinMM driver dispatch contract.
- **Dependencies**: Wine spec/loader mechanism and WinMM driver messaging model.
- **Integration role**: Connects external ACM/driver manager message dispatch to internal `ADPCM_DriverProc`.
- **Risks**:
  - Any signature mismatch would break driver dispatch at runtime.
  - `-private` indicates internal-style export expectations; external callers should still go through ACM framework.
- **Study notes**:
  - Minimal spec confirms module is message-dispatch based rather than a broad API surface.

## `sources/gaming/wine/dlls/msadp32.acm/msadp32.c`
- **Purpose**: Implements Wine’s Microsoft ADPCM ACM codec driver, mainly **ADPCM -> PCM decoding** plus ACM metadata/format negotiation.
- **Important symbols/config**:
  - Driver entry and dispatch: `ADPCM_DriverProc`.
  - Format catalogs: `PCM_Formats[]`, `ADPCM_Formats[]`.
  - ADPCM decode constants: `MS_Delta[]`, `MSADPCM_CoeffSet[]`.
  - Format helpers: `ADPCM_GetFormatIndex`, `init_wfx_adpcm`.
  - Stream lifecycle: `ADPCM_StreamOpen`, `ADPCM_StreamClose`, `ADPCM_StreamSize`, `ADPCM_StreamConvert`.
  - Decode engines:
    - Stereo ADPCM to PCM: `cvtSSms16K`.
    - Mono ADPCM to PCM: `cvtMMms16K`.
  - Sample utilities: `R16`, `W16`, `process_nibble`, `clamp_sample`, `C168`.
- **Dependencies**:
  - Win32/MM headers: `mmsystem.h`, `mmreg.h`, `msacm.h`, `msacmdrv.h`.
  - Wine infra: `wine/debug.h`, heap alloc/free, driver proc fallback (`DefDriverProc`).
  - Uses `MultiByteToWideChar` for driver detail strings.
- **Integration role**:
  - Acts as an ACM codec plugin responding to `ACMDM_*` and `DRV_*` messages.
  - Participates in format enumeration/suggestion and stream conversion in Wine multimedia stack.
  - Supports PCM<->ADPCM negotiation, but practical conversion implemented only for decode direction.
- **Risks**:
  - **Encoding unimplemented**: PCM->ADPCM path returns not supported (`FIXME`), despite some sizing/suggest logic existing.
  - **Narrow format support**: hardcoded sample rates/channels/bit depths; non-listed but structurally valid formats can fail.
  - **Block assumptions**: conversion depends on block-aligned buffering and `wSamplesPerBlock` math; malformed headers/data can truncate output.
  - **Invalid data handling**: safeguards stop conversion on bad predictor indexes (game-specific workarounds), potentially dropping remaining data.
  - `ADPCM_Reset` is empty, so no stateful recovery beyond stateless block processing.
- **Study notes**:
  - Decoder is block-based and mostly stateless per block, with explicit handling of ADPCM block headers then nibble expansion.
  - `ACMDM_STREAM_SIZE` logic is key for callers to pre-size buffers correctly.
  - Useful to compare with other Wine ACM drivers for parity on encode support and broader format acceptance.

