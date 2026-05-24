# Research: sources/gaming/wine/dlls/msgsm32.acm/msgsm32.acm.spec

Source group: `group-019075-824d741bb353`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msgsm32.acm/Makefile.in`
- **Purpose**: Build definition for Wine’s `msgsm32.acm` Audio Compression Manager (ACM) codec module.
- **Important symbols/config**:
  - `MODULE = msgsm32.acm`: names the produced ACM driver module.
  - `IMPORTS = $(GSM_PE_LIBS) winmm user32`: links libgsm-related libs plus WinMM/User32.
  - `EXTRAINCL = $(GSM_PE_CFLAGS)`: injects libgsm include/compiler flags.
  - `SOURCES = msgsm32.c`: single implementation unit.
- **Dependencies**:
  - Build-time and link-time dependency on GSM PE settings (`GSM_PE_LIBS`, `GSM_PE_CFLAGS`), likely configured globally in Wine build system.
  - Runtime Windows subsystem dependencies via `winmm` and `user32`.
- **Integration role**: Minimal module wiring that plugs this codec into Wine’s DLL/ACM build pipeline.
- **Risks**:
  - Misconfigured/absent GSM flags can break build or feature support.
  - Tight coupling to external libgsm configuration (e.g., WAV49 option availability is handled in C layer).
- **Study notes**:
  - Verify where `GSM_PE_LIBS`/`GSM_PE_CFLAGS` are defined to understand portability/build variants.
  - Confirm whether this module is always built or conditionally enabled by configure checks.

### `sources/gaming/wine/dlls/msgsm32.acm/msgsm32.acm.spec`
- **Purpose**: Export table for the ACM module.
- **Important symbols/config**:
  - `DriverProc` export is mapped to `GSM_DriverProc` and marked `-private`.
- **Dependencies**:
  - Depends on Wine spec/loader mechanism for stdcall export dispatch.
- **Integration role**: Entry-point contract between Wine’s driver manager/ACM framework and this codec implementation.
- **Risks**:
  - Signature mismatch here would break message dispatch at runtime.
  - `-private` suggests internal-use semantics; external expectations should not rely on public ABI beyond driver messaging.
- **Study notes**:
  - Confirm calling convention and parameter widths align with `GSM_DriverProc` definition on all target architectures.

### `sources/gaming/wine/dlls/msgsm32.acm/msgsm32.c`
- **Purpose**: Full ACM codec driver for GSM 6.10 in Wine, providing format enumeration/validation, stream lifecycle, and PCM↔GSM conversion.
- **Important symbols/config**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(gsm)` for logging.
  - `GSM_DriverDetails`: reports codec identity (`MM_MSFT_ACM_GSM610`) and metadata strings.
  - `GSM_FormatValidate`: strict validation for mono PCM16 and GSM610 (`nBlockAlign=65`, `wSamplesPerBlock=320`, etc.).
  - `gsm_rates[]`: supported sample rates `{8000,11025,22050,44100,48000,96000}`.
  - `GSM_FormatTagDetails` / `GSM_FormatDetails` / `GSM_FormatSuggest`: ACM query/suggestion surfaces.
  - `GSM_StreamOpen/Close`: creates/destroys `gsm` state; enforces same source/dest sample rate; requires `GSM_OPT_WAV49`.
  - `GSM_StreamSize`: deterministic size mapping (640 PCM bytes ↔ 65 GSM bytes framing).
  - `GSM_StreamConvert`: core encode/decode path using libgsm frame-index behavior and special 32/33-byte WAV49 packing.
  - `GSM_DriverProc`: central message dispatcher for `ACMDM_*` and `DRV_*`.
- **Dependencies**:
  - External libgsm API: `gsm_create`, `gsm_option`, `gsm_encode`, `gsm_decode`, `gsm_destroy`.
  - Wine/Win32 multimedia headers: `msacm.h`, `msacmdrv.h`, `mmreg.h`, `mmsystem.h`, etc.
  - Win32 UI dependency (`MessageBoxA`) for `DRV_CONFIGURE`.
- **Integration role**:
  - Implements Wine-side equivalent of `msgsm32.acm`, allowing apps using MS ACM to transcode GSM610 and PCM streams.
  - Acts as codec endpoint in Wine’s ACM driver ecosystem through `DriverProc`.
- **Risks**:
  - **Strict constraints**: mono-only and fixed GSM framing; unsupported input shapes fail fast.
  - **Libgsm feature dependency**: no `GSM_OPT_WAV49` => stream open failure.
  - **Buffer math sensitivity**: conversion logic depends on exact 65/640 and 32/33 split; off-by-one or malformed buffers can cause rejected conversions.
  - **Potential type/aliasing assumptions**: casts raw byte buffers to `gsm_signal*`; correctness depends on alignment/endianness expectations of libgsm/platform.
  - **No async/reset complexity handled**: many ACM messages explicitly unsupported or no-op by design.
- **Study notes**:
  - Track why sample rates include high values (48k/96k) despite GSM telephony origins; likely ACM compatibility rather than codec-native quality targets.
  - Compare behavior against native Windows `msgsm32.acm` for edge cases (partial-block handling, `ACM_STREAMCONVERTF_BLOCKALIGN` semantics).
  - Focus testing on boundary conditions:
    - non-multiple-of-640 PCM input with/without blockalign flag,
    - exact destination sizing checks,
    - invalid `cbSize`/`wSamplesPerBlock` for GSM formats.

