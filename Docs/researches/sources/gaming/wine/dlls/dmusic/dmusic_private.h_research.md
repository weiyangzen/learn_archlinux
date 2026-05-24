# Research: sources/gaming/wine/dlls/dmusic/dmusic_private.h

Source group: `group-018767-4b0abc9f17e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/dmusic/Makefile.in`
- **Purpose:** Build definition for `dmusic.dll` in Wine.
- **Important symbols/configuration:** `MODULE = dmusic.dll`, imported system/libs (`dxguid`, `uuid`, `ole32`, `advapi32`, `dsound`, `user32`, `winmm`), self-registration flag `VER_OLESELFREGISTER = 1`.
- **Dependencies:** Links COM/runtime pieces plus audio/MIDI stack (`dsound`, `winmm`).
- **Integration role:** Declares all core compilation units (`band`, `collection`, `instrument`, `port`, `wave`, etc.) that implement DirectMusic object model.
- **Risks/study notes:** Version strings are static and may diverge from real feature maturity; file list is the authoritative module boundary for this DLL.

## FILE: `sources/gaming/wine/dlls/dmusic/band.c`
- **Purpose:** Implements `IDirectMusicBand` loading/parsing and instrument download/unload behavior.
- **Important symbols/configuration:** `struct band`, `struct instrument_entry`, `create_dmband()`, `band_Download()`, `band_Unload()`, `band_send_messages()`, RIFF parsers `parse_dmbd_chunk()/parse_lbil_list()/parse_lbin_list()`.
- **Dependencies:** `dmobject` base helpers, RIFF chunk helpers, `IDirectMusicCollection`, `IDirectMusicPerformance`, `IDirectMusicGraph`, `IDirectMusicPort`.
- **Integration role:** Connects band metadata/instrument patches to runtime performance by downloading instruments and emitting patch messages (`DMUS_PATCH_PMSG`).
- **Risks:** Many unknown chunks are ignored with `FIXME`; `CreateSegment` marked semi-stub; partial failure during download can leave earlier instruments already downloaded.
- **Study notes:** Default collection resolution uses loader object `GUID_DefaultGMCollection`; per-instrument collection references can override band-level collection.

## FILE: `sources/gaming/wine/dlls/dmusic/buffer.c`
- **Purpose:** Implements `IDirectMusicBuffer` event packing/storage.
- **Important symbols/configuration:** `IDirectMusicBufferImpl`, `PackStructured`, `PackUnstructured`, `GetStartTime`, `SetUsedBytes`; buffer size aligned to 4 bytes.
- **Dependencies:** `dmksctrl.h` (for MIDI subtype GUID), DirectMusic event header macros/types.
- **Integration role:** Provides in-memory event container consumed by port playback (`IDirectMusicPort_PlayBuffer` in `port.c`).
- **Risks:** `TotalTime`, `ResetReadPtr`, `GetNextEvent` are stubs; read-iteration semantics are incomplete.
- **Study notes:** Structured MIDI validation only checks status-byte MSB; event timing is delta from first packed event (`start_time`).

## FILE: `sources/gaming/wine/dlls/dmusic/clock.c`
- **Purpose:** Basic `IReferenceClock` implementation used by MIDI ports.
- **Important symbols/configuration:** `IReferenceClockImpl`, `DMUSIC_CreateReferenceClockImpl()`, mutable `rtTime`.
- **Dependencies:** COM only; no real hardware clock source used here.
- **Integration role:** Supplies a clock object for simpler port implementations (`midi_port_create`).
- **Risks:** `AdviseTime`, `AdvisePeriodic`, `Unadvise` are stubs; `GetTime` returns stored field, not advancing wall clock.
- **Study notes:** Distinct from `dmusic.c` master clock, which uses `QueryPerformanceCounter`.

## FILE: `sources/gaming/wine/dlls/dmusic/collection.c`
- **Purpose:** Implements `IDirectMusicCollection` for DLS/SF2-backed instruments and waves.
- **Important symbols/configuration:** `struct collection`, `collection_GetInstrument`, `collection_EnumInstrument`, parsers for DLS (`parse_dls_chunk`) and SoundFont (`parse_sfbk_chunk`), wave pool mapping (`POOLTABLE/POOLCUE`).
- **Dependencies:** `instrument.c`, `wave.c`, `soundfont.h`, `dmobject` chunk parsing.
- **Integration role:** Central library object that maps patch->instrument and sample pool->wave object for runtime downloads.
- **Risks:** Heavy manual parsing and allocation path; many unknown chunks ignored; some early `E_OUTOFMEMORY` returns in SF2 conversion path can skip cleanup of temporary soundfont buffers.
- **Study notes:** Supports both classic DLS RIFF and SF2 (`sfbk`) import, converting SF2 presets/instruments into internal DLS-like objects.

## FILE: `sources/gaming/wine/dlls/dmusic/dmobject.c`
- **Purpose:** Shared base for DirectMusic COM objects and RIFF stream parsing utilities.
- **Important symbols/configuration:** `debugstr_dmguid`, `dump_DMUS_OBJECTDESC`, chunk API (`stream_get_chunk`, `stream_next_chunk`, `stream_chunk_get_*`), descriptor helpers (`dmobj_parsedescriptor`, `dmobj_parsereference`), generic `IDirectMusicObject/IPersistStream` forwarding methods.
- **Dependencies:** COM (`objbase`), DirectMusic headers (`dmusici/dmusicf/dmusics`), Wine debug.
- **Integration role:** Infrastructure layer used by most module objects (`band`, `collection`, `wave`) for descriptor parsing and loader-based reference resolution.
- **Risks:** `stream_read()` short-read check appears weak (`!read && read < size`), so partial nonzero short reads may not be flagged as intended.
- **Study notes:** `dmobj_parsedescriptor` supports multiple naming/GUID conventions (`UNFO/INFO`, `guid` vs `dlid`) via custom flags.

## FILE: `sources/gaming/wine/dlls/dmusic/dmobject.h`
- **Purpose:** Header contract for `dmobject.c` parsing helpers and base object layout.
- **Important symbols/configuration:** `struct chunk_entry`, `MAKE_IDTYPE`, stream helpers, `struct dmobject`, descriptor flag extensions (`DMUS_OBJ_NAME_INAM`, `DMUS_OBJ_NAME_INFO`, `DMUS_OBJ_GUID_DLID`).
- **Dependencies:** COM `IStream`, DirectMusic object types, Wine debug helpers.
- **Integration role:** Shared API used across parsing-heavy compilation units.
- **Risks/study notes:** Inline reset helpers (`stream_reset_chunk_data/start`) are critical for multi-pass parsing; misuse can desynchronize chunk iterators.

## FILE: `sources/gaming/wine/dlls/dmusic/dmusic.c`
- **Purpose:** Implements `IDirectMusic8` core object plus high-resolution master clock and system port enumeration.
- **Important symbols/configuration:** `IDirectMusic8Impl`, `master_clock`, `CreatePort`, `SetDirectSound`, `create_system_ports_list`, `dmusic_remove_port`.
- **Dependencies:** WinMM device enumeration, DirectSound, DirectMusic synth creation callbacks (`synth_port_create`, `midi_*_port_create`).
- **Integration role:** Top-level runtime manager: enumerates available ports, owns global clock, manages DSOUND handle and created ports.
- **Risks:** Several APIs are stub/semi-stub (`SetMasterClock`, external master clock, advise methods via clock); default port GUIDs for emulated ports are synthetic.
- **Study notes:** `GetDefaultPort` reads registry (`Software\Microsoft\DirectMusic\Defaults\DefaultOutputPort`) and falls back to `CLSID_DirectMusicSynth`.

## FILE: `sources/gaming/wine/dlls/dmusic/dmusic.idl`
- **Purpose:** COM registration/type metadata for coclasses.
- **Important symbols/configuration:** `DirectMusic` coclass (`IDirectMusic`) and `DirectMusicCollection` coclass (`IDirectMusicCollection`), `threading(both)`, ProgIDs.
- **Dependencies:** MIDL/Wine IDL toolchain.
- **Integration role:** Drives COM class registration and typelib-facing class identity.
- **Risks/study notes:** Only two coclasses declared here; other internal objects are created through runtime APIs/factories rather than public coclass entries.

## FILE: `sources/gaming/wine/dlls/dmusic/dmusic.spec`
- **Purpose:** Wine export table for DLL entry points.
- **Important symbols/configuration:** Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Implementations in `dmusic_main.c` and registration glue.
- **Integration role:** Defines external ABI surface for COM loading/registration.
- **Risks/study notes:** Minimal export surface by design; class availability is controlled through `DllGetClassObject`.

## FILE: `sources/gaming/wine/dlls/dmusic/dmusic_band.h`
- **Purpose:** Internal band-related declarations.
- **Important symbols/configuration:** `create_dmband`, `band_connect_to_collection`, `band_send_messages`, `band_add_instrument`.
- **Dependencies:** DirectMusic interfaces and `DMUS_IO_INSTRUMENT`.
- **Integration role:** Exposes non-public band helpers for other dmusic components (e.g., track/segment code outside this snippet).
- **Risks/study notes:** API is narrowly scoped and assumes caller manages COM lifetimes correctly.

## FILE: `sources/gaming/wine/dlls/dmusic/dmusic_main.c`
- **Purpose:** DLL main COM factory plumbing and misc helper utilities.
- **Important symbols/configuration:** `IClassFactoryImpl`, `DllGetClassObject`, static factories `DirectMusic_CF`/`Collection_CF`, patch conversion helpers `MIDILOCALE2Patch` and `Patch2MIDILOCALE`, debug dump functions.
- **Dependencies:** COM class factory interfaces, registry/Win32 headers, `music_create` and `collection_create`.
- **Integration role:** Entry point for COM activation of `CLSID_DirectMusic` and `CLSID_DirectMusicCollection`.
- **Risks:** `DllGetClassObject` only serves `IID_IClassFactory` and two CLSIDs; unsupported requests fail hard with `CLASS_E_CLASSNOTAVAILABLE`.
- **Study notes:** Patch conversion helpers are reused broadly (instrument parsing/download paths).

## FILE: `sources/gaming/wine/dlls/dmusic/dmusic_midi.h`
- **Purpose:** Lightweight MIDI protocol constants used by dmusic internals.
- **Important symbols/configuration:** `enum midi_message` status bytes, `enum midi_control` bank MSB/LSB controller IDs.
- **Dependencies:** Base Win headers only.
- **Integration role:** Shared semantic constants for MIDI message processing/construction.
- **Risks/study notes:** Small scope; includes both `MIDI_SYSTEM_RESET` and `MIDI_META` as `0xff` for different contexts.

## FILE: `sources/gaming/wine/dlls/dmusic/dmusic_private.h`
- **Purpose:** Central private header for dmusic module internals.
- **Important symbols/configuration:** Core structs (`IDirectMusic8Impl`, `IDirectMusicBufferImpl`, `IReferenceClockImpl`, `port_info`), factory prototypes, collection/instrument/wave helper declarations.
- **Dependencies:** DirectMusic, COM, DirectSound-related headers; internal headers (`dmobject.h`, `dmusic_wave.h`).
- **Integration role:** Defines cross-file contracts and internal object layouts.
- **Risks/study notes:** Any struct layout change here is high-impact across most compilation units.

## FILE: `sources/gaming/wine/dlls/dmusic/dmusic_wave.h`
- **Purpose:** Internal wave object creation/download API.
- **Important symbols/configuration:** `wave_create*`, `wave_download_to_port`, `wave_download_to_dsound`, `wave_get_duration`.
- **Dependencies:** `soundfont` forward decl, chunk parser type, DirectSound and DirectMusic port types.
- **Integration role:** Bridge between parsed sample data and downloadable/playable wave resources.
- **Risks/study notes:** Consumers must choose correct target path (port-download vs DSOUND buffer) based on playback pipeline.

## FILE: `sources/gaming/wine/dlls/dmusic/download.c`
- **Purpose:** Implements `IDirectMusicDownload` as raw downloadable binary container.
- **Important symbols/configuration:** `struct download` with flexible `data[]`, `download_create`, `download_GetBuffer`.
- **Dependencies:** COM base plus dmusic GUID/debug helpers.
- **Integration role:** Used by instrument/wave download paths and `IDirectMusicPortDownload`.
- **Risks/study notes:** Very thin wrapper; correctness depends on callers constructing valid `DMUS_DOWNLOADINFO` payloads.

## FILE: `sources/gaming/wine/dlls/dmusic/instrument.c`
- **Purpose:** Implements `IDirectMusicInstrument` and `IDirectMusicDownloadedInstrument`, including DLS/SF2 parsing and conversion to downloadable regions/articulations.
- **Important symbols/configuration:** `struct instrument`, `struct region`, `struct articulation`, parsers (`parse_ins_chunk`, `parse_lrgn_list`, `parse_lart_list`), SF2 conversion pipeline (`instrument_create_from_soundfont`, generator/modulator mapping tables), download/unload (`instrument_download_to_port`, `instrument_unload_from_port`).
- **Dependencies:** `collection` wave lookup, `soundfont.h`, DLS2 structs, port download APIs.
- **Integration role:** Core translation layer from high-level instrument metadata to synth-consumable download buffers (`DMUS_INSTRUMENT`, `DMUS_REGION`, `DMUS_ARTICULATION2`).
- **Risks:** Complex SF2 merge logic (preset/global/zone modulators) is error-prone; many warnings/stub fallbacks for unsupported modulation cases; manual allocation-heavy paths require careful failure auditing.
- **Study notes:** Includes practical compatibility tuning (attenuation adjustments) to better match expected SF2 playback behavior.

## FILE: `sources/gaming/wine/dlls/dmusic/port.c`
- **Purpose:** Implements DirectMusic port objects: synth-backed port (`IDirectMusicPort`, `IDirectMusicPortDownload`, `IDirectMusicThru`, `IKsControl`) and minimal MIDI in/out ports.
- **Important symbols/configuration:** `struct synth_port`, download tracking (`struct download_entry`), synth lifecycle (`synth_port_create`, activation, DSOUND binding), KS property handling for volume, MIDI-port stub vtables.
- **Dependencies:** DirectMusic synth/sink COM classes, DirectSound, instrument/wave download helpers.
- **Integration role:** Runtime endpoint for buffer playback and instrument/wave download into synth hardware/emulation.
- **Risks:** Many methods are stubs/semi-stubs (esp. MIDI port path and thru); channel-group storage is fixed-size `group[1]` while API allows changing group count; potential bounds/lifecycle hazards if callers use advanced features.
- **Study notes:** Download/unload tracks `dwDLId` and synth handles; unload supports async callback when synth cannot free immediately.

## FILE: `sources/gaming/wine/dlls/dmusic/soundfont.h`
- **Purpose:** Defines packed SoundFont 2.04 structures/enums and debug helpers.
- **Important symbols/configuration:** SF generator/modulator enums, `sf_preset/sf_bag/sf_mod/sf_gen/sf_instrument/sf_sample`, `struct soundfont` aggregate.
- **Dependencies:** Win types and Wine debug.
- **Integration role:** Data contract used by collection/instrument/wave SF2 parsing and conversion logic.
- **Risks/study notes:** `#pragma pack(push,1)` makes binary-layout assumptions explicit; any mismatch against SF2 spec breaks parsing correctness.

## FILE: `sources/gaming/wine/dlls/dmusic/wave.c`
- **Purpose:** Implements wave object loading, descriptor parsing, and download to synth/DirectSound.
- **Important symbols/configuration:** `struct wave`, RIFF WAVE parser (`parse_wave_chunk`, `parse_wsmp_chunk`), creators (`wave_create_from_chunk`, `wave_create_from_soundfont`), download helpers (`wave_download_to_port`, `wave_download_to_dsound`), duration calculation.
- **Dependencies:** `dmobject` helpers, SoundFont structures, DirectSound, port download APIs.
- **Integration role:** Represents sample assets referenced by instruments and collections, providing shared conversion paths for both DLS and SF2 sources.
- **Risks:** Limited loop/stereo handling (`>1 loop` and linked stereo report FIXME); correctness depends on format/data chunk presence and consistent stream cloning.
- **Study notes:** SF2 conversion materializes mono PCM stream via `CreateStreamOnHGlobal`, then reuses standard wave object path.

