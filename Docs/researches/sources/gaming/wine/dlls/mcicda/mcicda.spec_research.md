# Research: sources/gaming/wine/dlls/mcicda/mcicda.spec

Source group: `group-018994-40124c5ad46c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mcicda/Makefile.in`
- **Purpose:** Build definition for Wine’s `mcicda.dll` (MCI Audio CD driver).
- **Important config/symbols:**
  - `MODULE = mcicda.dll`
  - `IMPORTS = winmm user32` (MCI/multimedia + window notification plumbing)
  - `SOURCES = mcicda.c` (single translation unit)
- **Dependencies:** Relies on Wine build system plus imported DLL interfaces (`winmm`, `user32`).
- **Integration role:** Registers this DLL as a Wine multimedia driver component; ties source to exported driver entrypoint via `.spec`.
- **Risks/notes:** Very small file; most behavior risk is in `mcicda.c`, not build config.

### `sources/gaming/wine/dlls/mcicda/mcicda.c`
- **Purpose:** Implements Wine’s MCI CD-audio driver: open/close CD device, query status/TOC, play/pause/resume/stop/seek, door eject/load, and MCI notification behavior.
- **Core state and symbols:**
  - `WINE_MCICDAUDIO` stores per-device runtime state: open/share count, callbacks, time format, device handle, optional DirectSound playback thread/buffer, synchronization (`CRITICAL_SECTION`).
  - Time/frame helpers: `CDFRAMES_PERSEC`, `CDFRAMES_PERMIN`, `FRAME_OF_ADDR`, `FRAME_OF_TOC`, `MCICDA_CalcFrame`, `MCICDA_CalcTime`.
  - IO wrapper: `device_io(...)` centralizes `DeviceIoControl` and logs IOCTL names.
  - Playback paths:
    - **Digital playback path** via `dsound.dll` + `IOCTL_CDROM_RAW_READ` + `MCICDA_playLoop` thread filling DS buffer.
    - **Fallback hardware path** via `IOCTL_CDROM_PLAY_AUDIO_MSF`.
  - Command dispatch:
    - Driver lifecycle: `MCICDA_drvOpen`, `MCICDA_drvClose`.
    - MCI operations: `MCICDA_Open/Close/GetDevCaps/Info/Status/Set/Play/Stop/Pause/Resume/Seek`.
    - Entry point router: `MCICDA_DriverProc`.
- **Key configuration/behavior details:**
  - Red Book constants (`RAW_SECTOR_SIZE = 2352`) and fragment config (`CDDA_FRAG_SIZE`, `CDDA_FRAG_COUNT`) shape DS buffering.
  - Default time format is `MCI_FORMAT_MSF`; supports `MILLISECONDS`, `MSF`, `TMSF`.
  - Shareable open semantics implemented with `nUseCount` + `fShareable`.
  - Notification model is explicitly one-slot queue (`MCICDA_Notify` supersedes previous callback).
  - Includes compatibility quirks mirroring native Windows behavior (off-by-one frame on last track length, unsupported commands, partial notify behavior).
- **Dependencies:**
  - Win32 multimedia/driver APIs (`mci*`, `DefDriverProc`, `mciDriverNotify`).
  - CD-ROM IOCTL interfaces (`winioctl.h`, `ntddcdrm.h`) for TOC/Q-channel/read/play/seek/pause/resume/eject/load.
  - Optional DirectSound runtime loading (`LoadLibraryA("dsound.dll")`, `DirectSoundCreate`).
  - Threading/sync primitives (`CreateThread`, events, critical sections, interlocked pointer exchange).
- **Integration role:**
  - Serves as Wine’s `mcicda` backend behind MCI command messages from legacy multimedia apps/games.
  - Bridges high-level MCI command surface to low-level CD device control and optional software audio streaming.
- **Risks and edge cases:**
  - **Thread/resource lifecycle complexity:** DS objects/thread/event cleanup occurs in several paths; failure branches can be subtle.
  - **Notification semantics:** comments note native design limitations; completion notify is not universally emitted (especially non-`MCI_WAIT` play cases).
  - **Hardware/driver variance:** IOCTL success/error mapping may vary across platforms and drive types.
  - **Track-type skipping logic:** `MCICDA_SkipDataTracks` mutates requested frame; callers must tolerate adjusted start/end.
  - **Potential stale/error-prone assumptions:** direct device handle open path and CD drive letter heuristics are legacy-oriented.
- **Study notes:**
  - Start from `MCICDA_DriverProc` to map message flow.
  - Compare `MCICDA_Play` digital path vs hardware path for behavior differences.
  - Track how time format affects every command boundary (`FROM/TO`, status position/length).
  - Review callback supersede/abort handling around `MCICDA_Play` and `MCICDA_Stop` for race-prone behavior.

### `sources/gaming/wine/dlls/mcicda/mcicda.spec`
- **Purpose:** Declares exported driver entrypoint for Wine loader.
- **Important symbols/configuration:**
  - `DriverProc` exported as `-private`, mapped to `MCICDA_DriverProc`.
  - Signature uses five `long` arguments consistent with WinMM driver proc ABI.
- **Dependencies:** Must match implementation symbol in `mcicda.c` and module build metadata.
- **Integration role:** Connects DLL export table to multimedia driver dispatch system.
- **Risks/notes:** ABI/signature mismatch here would break command routing entirely; otherwise minimal.

