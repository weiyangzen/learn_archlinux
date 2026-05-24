# Research: sources/gaming/wine/dlls/dmime/paramcontroltrack.c

Source group: `group-018756-334ff251a8f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dmime/Makefile.in`
- **Purpose:** Build definition for `dmime.dll` (Wine’s DirectMusic Interactive Engine implementation).
- **Important symbols/configuration:** `MODULE=dmime.dll`, `PARENTSRC=../dmusic`, version metadata (`5,3,1,904`), and source list defining the compilation unit set.
- **Dependencies:** Imports `dxguid`, `uuid`, `dsound`, `ole32`, `user32`, `advapi32`, signaling COM + DirectSound + Win32 integration.
- **Integration role:** Central manifest tying together performance, segment, graph, audiopath, MIDI parsing, and track implementations.
- **Risks/study notes:** Source list is broad but many implementations are partial; coverage should be checked file-by-file against listed classes in IDL.

### `sources/gaming/wine/dlls/dmime/audiopath.c`
- **Purpose:** Implements `IDirectMusicAudioPath` plus `DirectMusicAudioPathConfig` object loading/parsing.
- **Important symbols/configuration:** `IDirectMusicAudioPathImpl`, `audio_path_config`, chunk parsers for `PORTCONFIGS`/`PCHANNELS`; helper setters `set_audiopath_*`; `path_config_get_audio_path_params()` derives `WAVEFORMATEX`, `DSBUFFERDESC`, `DMUS_PORTPARAMS`.
- **Dependencies:** `dmobject` parsing helpers, RIFF/chunk stream utilities, DirectSound buffer interfaces, `create_dmgraph`, performance interface callbacks.
- **Integration role:** Bridges loaded AudioPath config data to runtime buffer/port setup used by `performance.c::CreateAudioPath`.
- **Risks/study notes:** Many semi-stubs/TODO paths (`TOOL`, volume, pchannel conversion), assumes single port config / single pchannel mapping, limited buffer GUID support, minimal validation around null pointers in some path retrieval branches.

### `sources/gaming/wine/dlls/dmime/dmime.idl`
- **Purpose:** COM coclass registration contract for dmime objects.
- **Important symbols/configuration:** Coclasses for Performance, Segment, SegmentState, Graph, several track classes, AudioPath, WaveTrack with fixed CLSIDs/progids and `threading(both)`.
- **Dependencies:** Interfaces are defined in DirectMusic headers; this file maps CLSID/progid metadata for COM activation/registration.
- **Integration role:** Drives COM class exposure used by `CoCreateInstance` and `DllGetClassObject`.
- **Risks/study notes:** Includes `DirectMusicAudioPath` coclass, but class factory in `dmime_main.c` exposes `AudioPathConfig` not `AudioPath` directly, so activation pathways should be reviewed for completeness/compatibility.

### `sources/gaming/wine/dlls/dmime/dmime.spec`
- **Purpose:** Export table for the DLL entry points.
- **Important symbols/configuration:** Private stdcall exports for `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** COM loader/registration infrastructure.
- **Integration role:** Minimal bridge enabling COM runtime to load and query class objects.
- **Risks/study notes:** No custom exports beyond COM baseline; behavior quality depends entirely on corresponding implementations elsewhere.

### `sources/gaming/wine/dlls/dmime/dmime_main.c`
- **Purpose:** Implements class factory plumbing and CLSID-to-constructor dispatch via `DllGetClassObject`.
- **Important symbols/configuration:** `IClassFactoryImpl` wrapper with `fnCreateInstance`; static factories for core classes/tracks/audio-path-config.
- **Dependencies:** Creation functions declared in `dmime_private.h`; COM `IClassFactory`.
- **Integration role:** Single activation hub mapping incoming CLSIDs to concrete object constructors.
- **Risks/study notes:** Hard-coded `if/else` chain is straightforward but brittle for omissions; currently no class factory branch for `CLSID_DirectMusicAudioPath` despite IDL declaration.

### `sources/gaming/wine/dlls/dmime/dmime_private.h`
- **Purpose:** Internal header defining cross-module APIs and shared includes/types.
- **Important symbols/configuration:** Factory prototypes, segment-state lifecycle APIs, MIDI parser entry point, audiopath setter helpers, performance helper APIs.
- **Dependencies:** DirectMusic/DirectSound headers, `dmobject`, Wine list/debug utilities.
- **Integration role:** Contract layer coupling performance, segment, track, and parser modules.
- **Risks/study notes:** Declares broad inter-module surface; useful map for call graph audits. Any signature drift here can cause silent integration bugs.

### `sources/gaming/wine/dlls/dmime/graph.c`
- **Purpose:** Implements `IDirectMusicGraph` with tool chain storage and message stamping.
- **Important symbols/configuration:** `graph` struct with `tools` list; `tool_entry` stores `IDirectMusicTool*` + delivery flags; `graph_StampPMsg` advances tool cursor in `DMUS_PMSG`.
- **Dependencies:** `IDirectMusicTool` COM calls (`Init`, `GetMsgDeliveryType`), `dmobject` for descriptor parsing.
- **Integration role:** Reusable tool-routing component used directly and via performance/audiopath graph stages.
- **Risks/study notes:** `IPersistStream_Load` only parses descriptor (not full tool graph content); persistence is effectively incomplete.

### `sources/gaming/wine/dlls/dmime/lyricstrack.c`
- **Purpose:** `IDirectMusicLyricsTrack` skeleton with partial stream parsing for lyric events.
- **Important symbols/configuration:** `IDirectMusicTrack8` vtable mostly stubbed; loader parses `DMUS_FOURCC_LYRICSTRACK_LIST` and event header/text chunks.
- **Dependencies:** Chunk stream helpers and DirectMusic track interfaces.
- **Integration role:** Allows segment loader to instantiate and parse lyrics track data structurally.
- **Risks/study notes:** Runtime behavior methods (`Play`, params, clone, ex methods) are stubs; parsed lyric content is traced but not stored/used for playback output.

### `sources/gaming/wine/dlls/dmime/markertrack.c`
- **Purpose:** `IDirectMusicMarkerTrack` implementation with limited parameter support.
- **Important symbols/configuration:** Supports `GUID_Play_Marker` and `GUID_Valid_Start_Time` in `IsParamSupported`; `GetParam` acknowledges but does not implement semantics.
- **Dependencies:** Standard DirectMusic track interfaces and dmobject IPersistStream wrapper.
- **Integration role:** Placeholder track class so segments referencing marker tracks can instantiate.
- **Risks/study notes:** Most methods are stubs; persistence load is unimplemented; could mislead callers by returning success without functional effect.

### `sources/gaming/wine/dlls/dmime/midi.c`
- **Purpose:** Parses raw MIDI stream (`MThd`/`MTrk`) and builds DirectMusic segment tracks/events.
- **Important symbols/configuration:** `midi_parser` state, event decoder with running status, meta/sysex handling, note-state duration tracking, conversion to `DMUS_IO_SEQ_ITEM`, tempo/program/control handlers.
- **Dependencies:** `dmusic_midi.h` constants, `band_add_instrument`, `sequence_track_set_items`, `CoCreateInstance` for Band/Chord/Seq/Tempo tracks, loader collection retrieval.
- **Integration role:** Enables `segment.c` to load MIDI files directly into playable DirectMusic segments.
- **Risks/study notes:** Many MIDI features intentionally skipped/`FIXME`; recursive skip for text/meta events can deepen call stack on dense files; no hard guard on pathological event streams; `qsort` result is not reused for `sequence_track_set_items` ordering (items are passed before sorting).

### `sources/gaming/wine/dlls/dmime/paramcontroltrack.c`
- **Purpose:** `IDirectMusicParamControlTrack` class scaffold.
- **Important symbols/configuration:** Full `IDirectMusicTrack8` vtable present but nearly all behavior stubbed/not supported.
- **Dependencies:** dmobject IPersistStream wrapper and DirectMusic track interfaces.
- **Integration role:** COM-activatable class satisfying segment/loader expectations for this CLSID.
- **Risks/study notes:** Load is unimplemented; runtime methods return success or unsupported inconsistently, so behavior compatibility is low.

### `sources/gaming/wine/dlls/dmime/performance.c`
- **Purpose:** Core `IDirectMusicPerformance8` implementation including scheduling, message queue thread, MIDI output translation, notifications, port/channel routing, and audio-path creation.
- **Important symbols/configuration:** `performance` struct (graph/tool sub-interfaces, RB-tree channel blocks, message/notification queues, clock/latency, default path); internal PMSG types for segment tick/end; message thread using `CRITICAL_SECTION` + `CONDITION_VARIABLE`.
- **Dependencies:** DirectMusic/DirectSound COM APIs, `segment_state_*` callbacks, `audiopath` helpers, RB-tree utilities, IKsControl volume property.
- **Integration role:** Runtime orchestrator connecting segments/tracks, tool graph stamping, and actual port/buffer output.
- **Risks/study notes:** Large semi-stub surface (`PlaySegmentEx` flags handling, graph tool mgmt methods, time adjustment APIs, etc.); some error paths/success returns are permissive; concurrency correctness around queue/state operations is critical and should be stress-tested.

### `sources/gaming/wine/dlls/dmime/segment.c`
- **Purpose:** `IDirectMusicSegment8` implementation for segment metadata, track management, parameter routing, and stream loading (DirectMusic RIFF, MIDI, WAVE).
- **Important symbols/configuration:** `segment` with `DMUS_IO_SEGMENT_HEADER`, `tracks` list (`track_entry`), parsers for track forms/lists and segment chunk variants (DX7/8/9 header sizes).
- **Dependencies:** `parse_midi`, `wave_track_create_from_chunk`, COM track instantiation via class IDs embedded in stream, dmobject descriptor parsing.
- **Integration role:** Primary content container consumed by `performance`/`segmentstate`.
- **Risks/study notes:** Several methods are stubs (`SetPChannelsUsed`, `SetTrackConfig`, `GetAudioPathConfig`, `Compose`); clone depends on each track’s own `Clone` quality; parsing tolerates some malformed variants but can return generic unsupported errors.

### `sources/gaming/wine/dlls/dmime/segmentstate.c`
- **Purpose:** Implements runtime `IDirectMusicSegmentState8` playback state machine and segment-state graph wrapper.
- **Important symbols/configuration:** Per-track state entries with unique `track_id`, play/tick/end flow (`segment_state_play_chunk` with loop/repeat handling), auto-download/unload behavior.
- **Dependencies:** Segment APIs (`GetTrack`, loop points), performance notification/pmsg helpers, parent graph stamping.
- **Integration role:** Execution instance created per play request; drives track `InitPlay`/`Play`/`EndPlay` and segment lifecycle notifications.
- **Risks/study notes:** Extensive mutable timing logic (music/ref conversions, repeat/end heuristics) is subtle; many graph methods unimplemented; global static `next_track_id` is non-atomic and can race in multi-threaded creation scenarios.

### `sources/gaming/wine/dlls/dmime/segtriggertrack.c`
- **Purpose:** `IDirectMusicSegTriggerTrack` with parser for segment-trigger item lists/references.
- **Important symbols/configuration:** `segment_item` stores `DMUS_IO_SEGMENT_ITEM_HEADER`, referenced `IDirectMusicObject`, optional motif name; loader parses `SEGTRACK_LIST` -> `SEGMENTS_LIST` -> `SEGMENT_LIST`.
- **Dependencies:** `dmobj_parsereference`, chunk stream helpers, DirectMusic track interfaces.
- **Integration role:** Preserves trigger-track data model from stream and exposes class for segment loading.
- **Risks/study notes:** Playback/control methods are stubs; parsed items are retained but not executed; `SetParam`/`IsParamSupported` currently return success broadly, which may mask missing behavior.

