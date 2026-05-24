# Research: sources/gaming/wine/dlls/dmcompos/dmcompos_private.h

Source group: `group-018754-b6228fcfea06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dmcompos/Makefile.in`
- **Purpose:** Build definition for `dmcompos.dll` (Wine DirectMusic Composer module).
- **Important symbols/config:** `MODULE`, `IMPORTS` (`dxguid`, `uuid`, `ole32`, `advapi32`), `PARENTSRC=../dmusic`, version metadata, and `SOURCES` list defining compiled units.
- **Dependencies:** Links against COM/GUID and registry/runtime libraries; reuses shared DirectMusic infrastructure from parent source tree.
- **Integration role:** Declares the full composition of the DLL and ties IDL/C sources into Wine’s build system.
- **Risks:** Build succeeds even with many runtime stubs; functional completeness is not enforced here.
- **Study notes:** Source list is the best map of module surface: object types (`chordmap`, tracks, composer), class factory entrypoint, and IDL registration.

## `sources/gaming/wine/dlls/dmcompos/chordmap.c`
- **Purpose:** COM implementation of `IDirectMusicChordMap` plus related `IDirectMusicObject` and `IPersistStream`.
- **Important symbols/config:** `IDirectMusicChordMapImpl`, `dmchordmap_vtbl`, `dmobject_vtbl`, `persiststream_vtbl`, `create_dmchordmap`.
- **Dependencies:** `dmcompos_private.h`, shared `dmobject` helpers (`dmobject_init`, `dmobj_parsedescriptor`, stream chunk helpers), DirectMusic RIFF constants (`DMUS_FOURCC_CHORDMAP_FORM`).
- **Integration role:** Provides class instance creation and descriptor parsing for chord map assets; exposes `IUnknown`, `IDirectMusicObject`, `IPersistStream`.
- **Risks:** `GetScale` is a stub returning `S_OK`; `Load` mostly parses headers/descriptors and ignores unknown chunks, so behavior may be silently incomplete.
- **Study notes:** Good reference for Wine’s pattern of embedding `dmobject` into concrete COM types and delegating descriptor logic.

## `sources/gaming/wine/dlls/dmcompos/chordmaptrack.c`
- **Purpose:** `IDirectMusicTrack8` implementation for chord map track objects.
- **Important symbols/config:** `IDirectMusicChordMapTrack`, `dmtrack8_vtbl`, `persiststream_vtbl`, `create_dmchordmaptrack`.
- **Dependencies:** `dmobject` for `IPersistStream` plumbing and class ID setup.
- **Integration role:** Supplies the COM class behind `CLSID_DirectMusicChordMapTrack`; participates in segment track parameter protocol.
- **Risks:** Most track lifecycle/playback methods are stubs returning `S_OK`; this can falsely signal success. `GetParam/SetParam` only gate on `GUID_IDirectMusicChordMap` and do not implement actual data exchange.
- **Study notes:** `IsParamSupported` is one of few concrete behaviors; useful for capability probing tests.

## `sources/gaming/wine/dlls/dmcompos/composer.c`
- **Purpose:** `IDirectMusicComposer` implementation.
- **Important symbols/config:** `IDirectMusicComposerImpl`, `dmcomposer_vtbl`, `create_dmcomposer`, semi-stub `ComposeSegmentFromTemplate`.
- **Dependencies:** DirectMusic segment/track interfaces (`IDirectMusicSegment_GetTrack`, `Clone`), class IDs (`CLSID_DirectMusicStyleTrack`, `CLSID_DirectMusicChordMapTrack`).
- **Integration role:** Exposes the high-level composer COM class and minimal template-based compose behavior.
- **Risks:** Only one method has partial logic; others are stubs returning `S_OK`. `ComposeSegmentFromTemplate` validates presence of style/chordmap tracks but does not actually compose new musical content (just clones template).
- **Study notes:** Current behavior is closer to structural validation + clone than real composition; important when triaging app compatibility expectations.

## `sources/gaming/wine/dlls/dmcompos/dmcompos.idl`
- **Purpose:** COM coclass registration metadata for `dmcompos` classes.
- **Important symbols/config:** coclasses and CLSIDs for `DirectMusicChordMap`, `DirectMusicComposer`, `DirectMusicChordMapTrack`, `DirectMusicTemplate`, `DirectMusicSignPostTrack`; `threading(both)` and ProgIDs.
- **Dependencies:** MIDL/Wine IDL registration pipeline (`#pragma makedep register`).
- **Integration role:** Defines registry-visible COM identities matched by class factories and create functions.
- **Risks:** `DirectMusicTemplate` is declared but runtime factory is stubbed; registration can advertise unavailable functionality.
- **Study notes:** Cross-check CLSIDs here against `DllGetClassObject` dispatch for implementation completeness audits.

## `sources/gaming/wine/dlls/dmcompos/dmcompos.spec`
- **Purpose:** Export table for DLL entrypoints.
- **Important symbols/config:** Private exports `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Wine loader/spec mechanism.
- **Integration role:** Makes COM server lifecycle and class-object retrieval callable by COM runtime.
- **Risks:** Exports exist independently of feature completeness behind each class.
- **Study notes:** Confirms module is intended as a COM in-proc server only.

## `sources/gaming/wine/dlls/dmcompos/dmcompos_main.c`
- **Purpose:** Central class-factory implementation and `DllGetClassObject` routing.
- **Important symbols/config:** `IClassFactoryImpl`, static factory instances (`ChordMap_CF`, `Composer_CF`, `ChordMapTrack_CF`, `Template_CF`, `SignPostTrack_CF`), `create_direct_music_template` stub.
- **Dependencies:** COM base headers, `dmcompos_private.h`, `dmobject.h`, DirectMusic GUIDs/interfaces.
- **Integration role:** Maps CLSIDs to concrete constructor functions; enforces no-aggregation in `CreateInstance`.
- **Risks:** `DllGetClassObject` only returns factories when `riid == IID_IClassFactory`; other valid factory interface queries are rejected. `DirectMusicTemplate` always `CLASS_E_CLASSNOTAVAILABLE`.
- **Study notes:** Key dispatch hub for module capability matrix; first file to inspect when class activation fails.

## `sources/gaming/wine/dlls/dmcompos/dmcompos_private.h`
- **Purpose:** Private shared header for `dmcompos` sources.
- **Important symbols/config:** Includes core Win32/COM/DirectMusic headers, `COBJMACROS`, and constructor declarations (`create_dmchordmap`, `create_dmcomposer`, `create_dmchordmaptrack`, `create_dmsignposttrack`).
- **Dependencies:** Wine debug/list infrastructure and DirectMusic interface headers.
- **Integration role:** Common compile-time contract across implementation units.
- **Risks:** Minimal by itself; exposes only available constructors, so missing declarations can signal unimplemented classes.
- **Study notes:** Fast way to enumerate internally supported class constructors.

## `sources/gaming/wine/dlls/dmcompos/signposttrack.c`
- **Purpose:** `IDirectMusicTrack8` implementation for signpost track class plus `IPersistStream`.
- **Important symbols/config:** `IDirectMusicSignPostTrack`, `dmtrack8_vtbl`, `persiststream_vtbl`, `create_dmsignposttrack`.
- **Dependencies:** Shared `dmobject` persist/query helpers and DirectMusic track interfaces.
- **Integration role:** Provides COM class backing `CLSID_DirectMusicSignPostTrack`, wired into main class factory.
- **Risks:** Broad stub coverage; mixed return codes (`S_OK`, `E_NOTIMPL`) may lead to inconsistent caller behavior. `IPersistStream::Save` returns `E_NOTIMPL` after pointer check; load is non-functional.
- **Study notes:** Similar architecture to `chordmaptrack.c`; useful side-by-side for understanding expected track method surface despite limited implementation.

