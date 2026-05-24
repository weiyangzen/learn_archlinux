# Research: sources/gaming/wine/dlls/dmime/timesigtrack.c

Source group: `group-018757-4610b3f92d77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dmime/seqtrack.c`

- **Purpose:** Implements `CLSID_DirectMusicSeqTrack` as `IDirectMusicTrack8` + `IPersistStream`, loading sequence/curve data and emitting runtime `DMUS_PMSG` events during `Play`.
- **Important symbols/config:** `struct sequence_track` (`items`, `curve_items` arrays), `sequence_track_Play()`, `parse_seqt_chunk()`, `parse_curl_list()` (includes backward-compat parse path for older `DMUS_IO_CURVE_ITEM` size), `create_dmseqtrack()`, `sequence_track_set_items()`.
- **Dependencies:** `dmime_private.h`, `dmusic_midi.h`, stream/chunk helpers (`stream_next_chunk`, `stream_chunk_get_array`, etc.), DirectMusic interfaces (`IDirectMusicPerformance`, `IDirectMusicGraph`), MIDI constants (`MIDI_NOTE_ON`, `DMUS_PMSGT_*`).
- **Integration role:** Converts parsed track authoring data into scheduled note/midi/curve messages, stamps through graph, sends to performance engine with channel/track metadata.
- **Risks/gaps:** Many track methods are stubs/`E_NOTIMPL`; `Release()` does not free `items`/`curve_items` (leak risk); `parse_curl_list()` leaks temp `buffer` on `calloc` failure; `Play` logs unimplemented `segment_flags`/`segment_state` and may diverge from native behavior.
- **Study notes:** Good reference for Wine’s chunk-driven parser + message scheduling pipeline; compare behavior with `wave_track_Play` for broader DMIME event delivery patterns.

## `sources/gaming/wine/dlls/dmime/sysextrack.c`

- **Purpose:** Skeleton for `CLSID_DirectMusicSysExTrack` object wiring.
- **Important symbols/config:** `IDirectMusicSysExTrack` struct, `dmtrack8_vtbl`, `persiststream_vtbl`, `create_dmsysextrack()`.
- **Dependencies:** `dmime_private.h`, `dmobject_*` helpers, DirectMusic COM interfaces.
- **Integration role:** Currently mostly a placeholder so class creation/QI succeeds in segment loading pipelines.
- **Risks/gaps:** `Play`, `Init*`, `Clone`, `PlayEx`, `Get/SetParam*`, `Compose/Join` are stubs; `IPersistStream_Load` is not implemented but returns `S_OK`, which can hide unsupported data and cause silent no-op playback.
- **Study notes:** Treat as compatibility scaffolding, not functional SysEx handling.

## `sources/gaming/wine/dlls/dmime/tempotrack.c`

- **Purpose:** Implements tempo track object with parsed tempo items and limited parameter query/update support.
- **Important symbols/config:** `struct tempo_entry` list node, track-local `items` list, `tempo_track_GetParam()` for `GUID_TempoParam`, `tempo_track_SetParam()` for tempo insertion, `tempo_IPersistStream_Load()` for `DMUS_FOURCC_TEMPO_TRACK`.
- **Dependencies:** `dmime_private.h`, Wine list API, stream/chunk helpers, DirectMusic GUID contracts (`GUID_TempoParam`, `GUID_DisableTempo`, `GUID_EnableTempo`).
- **Integration role:** Provides tempo metadata to callers (`GetParam`) and can accumulate/modify tempo map (`SetParam`) after load.
- **Risks/gaps:** Playback path is stub (`Play` does not send tempo messages); `InitPlay`/`EndPlay` use dummy state; insertion logic in `SetParam` does not handle “insert before first element” cleanly (ordering bug risk for early times); many `*Ex` methods are stubs returning `S_OK`.
- **Study notes:** Functional mainly for in-memory tempo param retrieval/mutation, not full runtime tempo automation.

## `sources/gaming/wine/dlls/dmime/timesigtrack.c`

- **Purpose:** Implements time-signature track load path and minimal `IDirectMusicTrack` interface behavior.
- **Important symbols/config:** `IDirectMusicTimeSigTrack` with `DMUS_IO_TIMESIGNATURE_ITEM *items`, `parse_timetrack_list()`, `time_IPersistStream_Load()`, `dmtack_vtbl` (note: `IDirectMusicTrack`, not Track8).
- **Dependencies:** `dmime_private.h`, chunk parser helpers, DirectMusic GUIDs (`GUID_TimeSignature`, enable/disable time signature).
- **Integration role:** Parses and stores timesig items from `DMUS_FOURCC_TIMESIGTRACK_LIST` / `DMUS_FOURCC_TIMESIGNATURE_TRACK`; advertises parameter support.
- **Risks/gaps:** Playback and clone/init paths are stubs; `GetParam(GUID_TimeSignature)` not implemented (returns `DMUS_E_NOT_FOUND`); notifications return `S_OK` but are stubs; no advanced Track8 methods in this implementation.
- **Study notes:** Data ingestion exists, but downstream consumption is largely unimplemented.

## `sources/gaming/wine/dlls/dmime/wavetrack.c`

- **Purpose:** Implements wave track parsing, object lifetime, wave download/unload, and message emission for scheduled wave playback.
- **Important symbols/config:** `struct wave_track` with global header and `parts` list; nested `wave_part` / `wave_item`; `wave_track_Play()`, `wave_track_SetParam()` (notably `GUID_DownloadToAudioPath` and `GUID_UnloadFromAudioPath`), parsing helpers `parse_wave_part()` / `parse_wave_item()`, `wave_track_create_from_chunk()`.
- **Dependencies:** `dmime_private.h`, `dmusic_wave.h`, list API, chunk helpers, DirectMusic graph/performance/audio-path interfaces, DirectSound buffer/object conversion helpers (`wave_download_to_dsound`, `performance_get_dsound`, `wave_create_from_chunk`, `wave_get_duration`).
- **Integration role:** Bridges authored wave references to runtime DirectSound buffers and sends `DMUS_PMSGT_WAVE` messages with per-track/part/item timing and volume/pitch.
- **Risks/gaps:** Multiple stubs (`Init*`, `Clone`, `PlayEx`, `Get/SetParamEx`, composition); `wave_IPersistStream_Load` has precedence bug in `if ((hr = stream_get_chunk(stream, &wavt) != S_OK))` (assigns boolean to `hr`); potential time-domain mismatch (`rtTime`/`REFERENCE_TIME` fields compared to `MUSIC_TIME` bounds); partial flag handling only (`START|SEEK|DIRTY|LOOP`).
- **Study notes:** Most complete file in this group for real playback path; good target for validating parser robustness and message-timing correctness first.

