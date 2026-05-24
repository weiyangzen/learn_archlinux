# Research: sources/gaming/wine/dlls/midimap/midimap.spec

Source group: `group-019026-716b037e7cfb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/wine/dlls/midimap/Makefile.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/midimap/Makefile.in)
- **Purpose:** Build definition for Wine’s MIDI mapper DLL.
- **Important config/symbols:** `MODULE = midimap.dll`; `SOURCES = midimap.c`; `IMPORTS = winmm user32 advapi32`.
- **Dependencies:**  
`winmm` for MIDI device APIs, `advapi32` for registry access, `user32` for driver configure UI path (`MessageBoxA`).
- **Integration role:** Registers this directory as a standalone multimedia driver module in Wine’s build.
- **Risks:** Minimal file-level risk; correctness depends on `midimap.c` behavior and imported DLL ABI compatibility.
- **Study notes:** This file confirms midimap is intentionally thin: one C translation unit + three core Windows subsystems.

### [sources/gaming/wine/dlls/midimap/midimap.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/midimap/midimap.c)
- **Purpose:** Implements Wine’s `MOD_MAPPER`-style MIDI output mapper driver, translating one logical MIDI output into mapped physical `midiOut` ports/channels.
- **Important symbols/configuration:**
- `MIDIOUTPORT`: per-device state (`name`, `loaded`, `hMidi`, `uDevID`, optional patch map, channel remap array).
- `MIDIMAPDATA`: per-open-instance state (`ChannelMap[16]`, callback descriptor, running status, callback flags).
- `midiOutPorts` / `numMidiOutPorts`: global discovered output device table.
- Registry-driven mapping loaders:
  - `MIDIMAP_LoadSettingsDefault` (single device target),
  - `MIDIMAP_LoadSettingsScheme` (channel mask scheme under HKLM),
  - `MIDIMAP_LoadSettings` (HKCU MIDIMap selection logic).
- Message handlers: `modOpen`, `modClose`, `modData`, `modLongData`, `modPrepare`, `modUnprepare`, `modReset`, `modGetDevCaps`, volume stubs.
- Entry points: `MIDIMAP_modMessage` (MM driver message dispatcher), `MIDIMAP_DriverProc` (generic driver proc), plus `MIDIMAP_drvOpen/Close`.
- **Dependencies:**
- WinMM APIs: `midiOutGetNumDevs`, `midiOutGetDevCapsW`, `midiOutOpen/Close/Reset`, `midiOutShortMsg`, `midiOutLongMsg`, header prepare/unprepare.
- Registry APIs: `RegOpenKey*`, `RegQueryValueEx*`, `RegEnumKeyW`, `RegCloseKey`.
- Driver callback plumbing: `DriverCallback`.
- Wine diagnostics: `WINE_DEFAULT_DEBUG_CHANNEL(midi)`, `winediag`.
- **Integration role:** Sits between app-level MIDI output calls and concrete system MIDI endpoints, emulating Windows mapper registry behavior (XP-style `szPname` and older scheme/instrument forms).
- **Risks / correctness concerns:**
- Potential null dereference in `modData` system-message path (`0xF0` branch dereferences `mom->ChannelMap[chn]` without null check).
- `MIDIMAP_LoadSettingsScheme` opens `hPortKey` per enum entry but never closes it (handle leak risk).
- `MIDIMAP_LoadSettings` calls `RegCloseKey(hKey)` even when initial `RegOpenKeyA` fails (handle validity risk).
- `modLongData` may send the same long buffer repeatedly to the same physical port when multiple channels map to one device.
- `modSetVolume` is effectively stubbed; behavior diverges from native comment expectations.
- Legacy pointer validation via `IsBadReadPtr` is fragile/deprecated-style logic.
- TODOs noted in file remain open: notification completeness and `.idf` instrument definition loading.
- **Study notes:**
- Mapping precedence: `szPname` -> scheme if `UseScheme` -> `CurrentInstrument` fallback -> default device.
- The code intentionally supports `#<n>` synthetic device selection in registry names.
- Driver startup warns when only “Midi Through”-type ports are seen, signaling likely no software synth path.

### [sources/gaming/wine/dlls/midimap/midimap.spec](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/midimap/midimap.spec)
- **Purpose:** Export table for the DLL.
- **Important symbols/configuration:**
- Private stdcall exports: `DriverProc` -> `MIDIMAP_DriverProc`, `modMessage` -> `MIDIMAP_modMessage`.
- `modmCallback` declared as `stub`.
- **Dependencies:** Must match function signatures/ABI in `midimap.c` and Wine loader expectations.
- **Integration role:** Defines callable entry points used by Wine multimedia driver dispatch infrastructure.
- **Risks:** `modmCallback` unimplemented; if any caller relies on it, behavior is incomplete.
- **Study notes:** `-private` indicates these exports are internal-facing in Wine rather than public application API surface.

