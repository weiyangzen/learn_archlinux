# Research: sources/gaming/wine/dlls/dmstyle/dmstyle_private.h

Source group: `group-018763-d6ba458b749d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dmstyle/Makefile.in`
- **Purpose:** Build definition for `dmstyle.dll` (Wine DirectMusic Style engine).
- **Important config/symbols:** `MODULE=dmstyle.dll`, `PARENTSRC=../dmusic`, version metadata, source list for style + track COM classes.
- **Dependencies:** Links against `dxguid`, `uuid`, `ole32`, `advapi32`.
- **Integration role:** Entry point for compiling/registering the dmstyle subsystem inside Wine’s DirectMusic tree.
- **Risks/study notes:** Source list includes multiple partially stubbed tracks; feature completeness depends heavily on per-file implementation status.

## `sources/gaming/wine/dlls/dmstyle/auditiontrack.c`
- **Purpose:** COM implementation of `IDirectMusicAuditionTrack` via `IDirectMusicTrack8` + `IPersistStream`.
- **Important symbols:** `IDirectMusicAuditionTrack`, `dmtrack8_vtbl`, `persiststream_vtbl`, `create_dmauditiontrack`.
- **Dependencies:** `dmstyle_private.h`, shared `dmobject` helper for COM object/stream plumbing.
- **Integration role:** Instantiated by class factory (`CLSID_DirectMusicAuditionTrack`) from `dmstyle_main.c`.
- **Risks:** Almost all runtime methods are stubs returning `S_OK`; callers can receive success without behavior. `IPersistStream::Load` is unimplemented but returns `S_OK`.
- **Study notes:** Param support advertises several GUIDs (`GUID_Variations`, `GUID_Valid_Start_Time`, etc.) but logic is placeholder.

## `sources/gaming/wine/dlls/dmstyle/chordtrack.c`
- **Purpose:** `IDirectMusicChordTrack` implementation with partial stream parsing.
- **Important symbols:** `IDirectMusicChordTrack::dwScale`, `parse_chordtrack_list`, `IPersistStreamImpl_Load`, `create_dmchordtrack`.
- **Dependencies:** `dmobject`, chunk structs/constants from DirectMusic headers (`DMUS_FOURCC_*`, `DMUS_IO_CHORD`, `DMUS_IO_SUBCHORD`).
- **Integration role:** Loads chord-track data from RIFF chunks and exposes track COM surface.
- **Risks:** Playback/compose APIs are mostly stubs. Parser logs detailed body/subchord data but persists little (mostly `dwScale`), so loaded musical data is not functionally used.
- **Study notes:** Good reference for old-style manual `IStream_Read` chunk walking in this module.

## `sources/gaming/wine/dlls/dmstyle/commandtrack.c`
- **Purpose:** `IDirectMusicCommandTrack` with command-list loading from stream.
- **Important symbols:** `IDirectMusicCommandTrack::Commands`, `DMUS_PRIVATE_COMMAND`, `IPersistStreamImpl_Load`.
- **Dependencies:** Wine `list.h`, DirectMusic `DMUS_IO_COMMAND`, `dmobject`.
- **Integration role:** Parses `DMUS_FOURCC_COMMANDTRACK_CHUNK` into in-memory command list for later parameter/query use.
- **Risks:**  
  - `Release` frees `This` but does not free entries in `Commands` list (leak).  
  - Uses file-declared struct size (`dwSizeOfStruct`) to read into fixed `pCommand`; oversized values can overflow memory.  
  - Core track behavior methods remain stubs.
- **Study notes:** One of few track files with real load-time data structure population.

## `sources/gaming/wine/dlls/dmstyle/dmstyle.idl`
- **Purpose:** COM coclass registration metadata for dmstyle classes.
- **Important symbols:** CLSID/ProgID mappings for Section, Style, ChordTrack, CommandTrack, StyleTrack, MotifTrack, AuditionTrack, MuteTrack, MelodyFormulationTrack.
- **Dependencies:** MIDL/typelib registration path via `#pragma makedep register`.
- **Integration role:** Defines COM identity surfaced through registration and class factory lookup.
- **Risks:** Declares `DirectMusicMelodyFormulationTrack`, but no matching class factory is shown in `dmstyle_main.c`.
- **Study notes:** Useful map for CLSID-to-implementation cross-checking.

## `sources/gaming/wine/dlls/dmstyle/dmstyle.spec`
- **Purpose:** DLL export spec.
- **Important symbols:** Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Wine loader/spec system.
- **Integration role:** Minimal COM server contract for registration and class object retrieval.
- **Risks/study notes:** Exports are private; behavior depends on implementations elsewhere (only `DllGetClassObject` is in provided code).

## `sources/gaming/wine/dlls/dmstyle/dmstyle_main.c`
- **Purpose:** Core COM class-factory dispatcher for dmstyle DLL.
- **Important symbols:** `IClassFactoryImpl`, `classfactory_vtbl`, static factory instances (`Style_CF`, `ChordTrack_CF`, etc.), `DllGetClassObject`.
- **Dependencies:** COM base headers, `dmstyle_private.h`, `dmobject.h`.
- **Integration role:** Central bridge from CLSID requests to per-class `create_*` constructors.
- **Risks:**  
  - `DllGetClassObject` only serves requests when `riid == IID_IClassFactory`; IID_IUnknown request path is not handled.  
  - `create_direct_music_section` is stubbed (`CLASS_E_CLASSNOTAVAILABLE`).
- **Study notes:** Factory objects are static/non-heap (`AddRef`/`Release` fixed values), which is intentional Wine pattern.

## `sources/gaming/wine/dlls/dmstyle/dmstyle_private.h`
- **Purpose:** Internal shared header for dmstyle sources.
- **Important symbols:** Constructor declarations (`create_dmstyle`, `create_dmstyletrack`, etc.), `DMUS_PRIVATE_COMMAND`.
- **Dependencies:** Win32 COM headers, Wine debug/list helpers, DirectMusic headers (`dmusici.h`, `dmusicf.h`, `dmusics.h`).
- **Integration role:** Common type/API contract across all track/style implementation units.
- **Risks/study notes:** `DMUS_PRIVATE_COMMAND` embeds `IDirectMusicCollection*` reference pointer; lifecycle management must be audited in loaders/destructors.

## `sources/gaming/wine/dlls/dmstyle/dmutils.h`
- **Purpose:** Small helper definitions for chunk parsing.
- **Important symbols:** `DMUS_PRIVATE_CHUNK` (`FOURCC fccID`, `DWORD dwSize`).
- **Dependencies:** DirectMusic/Win32 chunk types.
- **Integration role:** Used by older/manual loaders (`chordtrack.c`) for stream chunk framing.
- **Risks/study notes:** Lightweight but legacy style; newer code in `style.c` uses richer `chunk_entry`/stream helpers instead.

## `sources/gaming/wine/dlls/dmstyle/motiftrack.c`
- **Purpose:** `IDirectMusicMotifTrack` COM object.
- **Important symbols:** `dmtrack8_vtbl`, `persiststream_vtbl`, `create_dmmotiftrack`.
- **Dependencies:** `dmobject` wrappers and DirectMusic GUID parameter set.
- **Integration role:** Exposed via class factory as motif track type.
- **Risks:** Most functionality stubbed; `IPersistStream::Load` returns success without loading data.
- **Study notes:** Parameter support list includes time-signature/variation GUIDs, but actual behavior is placeholder.

## `sources/gaming/wine/dlls/dmstyle/mutetrack.c`
- **Purpose:** `IDirectMusicMuteTrack` COM implementation.
- **Important symbols:** `GUID_MuteParam` handling in `GetParam`/`SetParam`, `create_dmmutetrack`.
- **Dependencies:** `dmobject` + DirectMusic track interfaces.
- **Integration role:** Available from `DllGetClassObject` as mute track class.
- **Risks:** Parameter methods mostly stub semantic behavior; notification methods explicitly `E_NOTIMPL`; stream load/save not implemented.
- **Study notes:** Slightly stricter than other tracks for unsupported params (`DMUS_E_TYPE_UNSUPPORTED`).

## `sources/gaming/wine/dlls/dmstyle/style.c`
- **Purpose:** Main `IDirectMusicStyle8` implementation with substantive RIFF parsing.
- **Important symbols:**  
  - Data structs: `style`, `style_pattern`, `style_part`, `style_part_ref`, `style_band`.  
  - Parsing helpers: `parse_part_list`, `parse_pttn_list`, `parse_pref_list`, `parse_style_band`, `style_persist_stream_Load`.  
  - Public methods: `style_GetBand`, `style_EnumMotif`, object descriptor parser.
- **Dependencies:** `dmobject` descriptor/reference helpers, chunked stream helpers (`stream_get_chunk`, `stream_next_chunk`, etc.), `CLSID_DirectMusicBand`.
- **Integration role:** Core style asset loader; builds in-memory representation of parts/patterns/bands and exposes limited query APIs.
- **Risks:**  
  - Many style APIs remain stubs (`GetMotif`, `EnumPattern`, tempo/time-sig getters, chordmap accessors).  
  - `parse_pref_list` swallows parse failures by returning `S_OK` unconditionally at end.  
  - Chord-map reference chunk currently unhandled (`FIXME`).
- **Study notes:** This is the most complete file in the module; best starting point for understanding real dmstyle loading behavior.

## `sources/gaming/wine/dlls/dmstyle/styletrack.c`
- **Purpose:** `IDirectMusicStyleTrack` implementation linking timestamps to style references.
- **Important symbols:** `style_item {timestamp, dmstyle}`, `parse_style_ref`, `IPersistStreamImpl_Load`, `GUID_IDirectMusicStyle` handling in `GetParam`.
- **Dependencies:** `dmobj_parsereference`, chunk helpers, `IDirectMusicObject`/`IDirectMusicStyle8`.
- **Integration role:** Loads `DMUS_FOURCC_STYLE_TRACK_LIST` and resolves embedded style references into runtime objects.
- **Risks:**  
  - Runtime methods (`Play`, `InitPlay`, etc.) are stubs.  
  - `parse_style_ref` appears to leak `IDirectMusicObject *dmobj` on success path (QI result kept, original interface not released).  
  - `GetParam(GUID_IDirectMusicStyle)` returns first item without timestamp selection logic.
- **Study notes:** Demonstrates how track-level references are resolved through `dmobj_parsereference`; good integration bridge with style object loading.

