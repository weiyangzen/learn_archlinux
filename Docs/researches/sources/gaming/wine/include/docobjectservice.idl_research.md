# Research: sources/gaming/wine/include/docobjectservice.idl

Source group: `group-019929-2087ab6ddebe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/include/dmdls.h`
- **Purpose:** Defines DirectMusic DLS download wire/layout structures used to send instruments, regions, articulations, waves, and extension chunks to synth/port download APIs.
- **Important symbols/configuration:** `DMUS_DOWNLOADINFO_*` types, `DMUS_INSTRUMENT_GM_INSTRUMENT`, `DMUS_MIN_DATA_SIZE`, `DMUS_*` structs (`DMUS_INSTRUMENT`, `DMUS_REGION`, `DMUS_WAVE`, `DMUS_ARTICULATION2`, etc.), local `REFERENCE_TIME` and `mmioFOURCC` fallback definitions.
- **Dependencies:** `dls1.h` types (`RGNRANGE`, `WAVELINK`, `WSMPL`, `WLOOP`, `WAVEFORMATEX`) and Win32 scalar types.
- **Integration role:** Shared ABI contract between collection/instrument loaders and `IDirectMusicPortDownload`/synth download paths.
- **Risks:** Many index-linked records (`ul*Idx`) and variable-tail structs (`WLOOP[1]`, `byData[DMUS_MIN_DATA_SIZE]`) are error-prone if size/offset math is wrong.
- **Study notes:** Track where `dwDLType` and offset tables are validated before download/unload.

## FILE: `sources/gaming/wine/include/dmerror.h`
- **Purpose:** Central HRESULT definitions for DirectMusic success and failure codes.
- **Important symbols/configuration:** `DMUS_ERRBASE`, `MAKE_DMHRESULTSUCCESS`, `MAKE_DMHRESULTERROR`, large `DMUS_S_*` and `DMUS_E_*` catalog.
- **Dependencies:** `HRESULT`, `FACILITY_DIRECTMUSIC`, `MAKE_HRESULT`.
- **Integration role:** Common error vocabulary across DirectMusic core/performance/synth/loader components.
- **Risks:** Facility/base mismatch with external headers would break error identity checks.
- **Study notes:** Good anchor for mapping runtime failures to API surface areas (port, loader, script, audiopath).

## FILE: `sources/gaming/wine/include/dmksctrl.h`
- **Purpose:** Defines Kernel Streaming control interface (`IKsControl`) and KS property/method/event identifiers needed by DirectMusic/media paths.
- **Important symbols/configuration:** `KSIDENTIFIER`, `KSPROPERTY`/`KSMETHOD`/`KSEVENT`, `KSPROPERTY_TYPE_*`, `KSMETHOD_TYPE_*`, `IID_IKsControl`, DirectMusic/MIDI subtype GUIDs.
- **Dependencies:** `objbase.h` / COM fundamentals (`IUnknown`, `GUID`).
- **Integration role:** Bridge layer for property/method/event calls into KS-style components.
- **Risks:** Pack(8) and exact method signatures are ABI-sensitive; C interface macro misuse can silently corrupt calls.
- **Study notes:** Check users of `KsProperty()` for buffer sizing and `BytesReturned` handling.

## FILE: `sources/gaming/wine/include/dmo.h`
- **Purpose:** Convenience umbrella header for DMO stack.
- **Important symbols/configuration:** Includes `mediaerr.h`, `mediaobj.h`, `dmoreg.h`, `dmort.h`; `FIX_LOCK_NAME` guard renames `Lock` during include.
- **Dependencies:** DMO media object headers.
- **Integration role:** Single include point for components needing both DMO interfaces and registry/runtime helpers.
- **Risks:** Macro remapping (`Lock`) can clash if include order is inconsistent.
- **Study notes:** Minimal logic; most behavior is in included headers.

## FILE: `sources/gaming/wine/include/dmodshow.idl`
- **Purpose:** IDL for DirectShow DMO wrapper filter interop.
- **Important symbols/configuration:** `CLSID_DMOWrapperFilter`, `CLSID_DMOFilterCategory`, `IDMOWrapperFilter::Init(REFCLSID clsid, REFCLSID category)`.
- **Dependencies:** `unknwn.idl`, `objidl.idl`, `mediaobj.idl`.
- **Integration role:** Allows hosting a DMO as a DirectShow filter via wrapper initialization.
- **Risks:** Wrong category/CLSID pairing causes activation failures at runtime.
- **Study notes:** Focus on class factory/registration path where wrapper CLSID is consumed.

## FILE: `sources/gaming/wine/include/dmoreg.h`
- **Purpose:** Declares DMO registration, enumeration, and metadata APIs plus category GUIDs.
- **Important symbols/configuration:** `DMO_PARTIAL_MEDIATYPE`, `DMORegister/DMOUnregister/DMOEnum/DMOGetTypes/DMOGetName`, `DMO_REGISTERF_IS_KEYED`, `DMO_ENUMF_INCLUDE_KEYED`, `DMOCATEGORY_*`.
- **Dependencies:** `mediaobj.h` (`IEnumDMO`, media type definitions).
- **Integration role:** Registry-facing discovery mechanism for available DMOs and their supported media types.
- **Risks:** Partial media type filters can over/under-match; keyed registration behavior can be surprising.
- **Study notes:** Compare enum filters to actual category usage in consuming code.

## FILE: `sources/gaming/wine/include/dmort.h`
- **Purpose:** Declares DMO runtime helpers for `DMO_MEDIA_TYPE` lifecycle.
- **Important symbols/configuration:** `MoCopyMediaType`, `MoCreateMediaType`, `MoDeleteMediaType`, `MoDuplicateMediaType`, `MoFreeMediaType`, `MoInitMediaType`.
- **Dependencies:** `DMO_MEDIA_TYPE` from DMO headers.
- **Integration role:** Shared memory-management contract for media type allocation/copy/free.
- **Risks:** Mixing these helpers with manual allocation can leak or double-free format blocks.
- **Study notes:** Verify each call site pairs create/init/copy with matching free/delete semantics.

## FILE: `sources/gaming/wine/include/dmplugin.h`
- **Purpose:** Declares DirectMusic performance-layer plugin APIs: tool and track COM interfaces, related CLSIDs/IIDs, and track flags.
- **Important symbols/configuration:** `IDirectMusicTool`, `IDirectMusicTool8`, `IDirectMusicTrack`, `IDirectMusicTrack8`, many `CLSID_DirectMusic*Track` values, `DMUS_TRACKF_FLAGS`, tools registry path.
- **Dependencies:** `windows.h`, `objbase.h`, `mmsystem.h`, `dmusici.h`.
- **Integration role:** Extensibility point for graph processing and segment track behavior.
- **Risks:** C macro `IDirectMusicTool8_Flush` signature appears inconsistent with method prototype (missing `rtTime` argument in macro form), which can break C callers.
- **Study notes:** Validate CINTERFACE macro layer against vtable signatures before relying on macro wrappers.

## FILE: `sources/gaming/wine/include/dmusbuff.h`
- **Purpose:** Defines low-level DirectMusic event-buffer layout helpers.
- **Important symbols/configuration:** `QWORD_ALIGN`, `DMUS_EVENT_SIZE(cb)`, `DMUS_EVENTHEADER` (`cbEvent`, `dwChannelGroup`, `rtDelta`, `dwFlags`), `DMUS_EVENT_STRUCTURED`.
- **Dependencies:** `dmdls.h` for `REFERENCE_TIME`.
- **Integration role:** Shared event packing contract used by `IDirectMusicBuffer` and port/synth playback paths.
- **Risks:** Incorrect alignment/size computation causes corrupted event iteration.
- **Study notes:** Confirm producer/consumer both apply `QWORD_ALIGN` identically.

## FILE: `sources/gaming/wine/include/dmusicc.h`
- **Purpose:** Core DirectMusic API definitions for ports, buffers, downloads, and master clock management.
- **Important symbols/configuration:** Core CLSIDs/IIDs (`IDirectMusic*`, `IDirectMusicPort*`, etc.), port/buffer/synth structures (`DMUS_PORTCAPS`, `DMUS_PORTPARAMS8`, `DMUS_SYNTHSTATS8`, `DMUS_BUFFERDESC`), extensive capability/feature/priority/busid flags, interfaces `IDirectMusic`, `IDirectMusic8`, `IDirectMusicPort`, `IDirectMusicBuffer`, `IDirectMusicPortDownload`, etc.
- **Dependencies:** `windows.h`, `objbase.h`, `mmsystem.h`, `dls1.h`, `dmerror.h`, `dmdls.h`, `dsound.h`, `dmusbuff.h`, `strmif.h`.
- **Integration role:** Foundation layer below `dmusici.h` (performance API) and `dmusics.h` (software synth interface).
- **Risks:** Very ABI-sensitive (pack(8), COM vtables, many shared structs). Large flag surface increases incompatibility risk if constants diverge from native behavior.
- **Study notes:** Map lifecycle path: `IDirectMusic::CreatePort` -> `IDirectMusicPort::PlayBuffer/DownloadInstrument` -> synth interaction.

## FILE: `sources/gaming/wine/include/dmusicf.h`
- **Purpose:** DirectMusic file-format constants and serialized struct definitions for RIFF-based objects (segments, styles, tracks, scripts, containers, wave tracks, etc.).
- **Important symbols/configuration:** Massive `DMUS_FOURCC_*` chunk/form/list IDs, numerous persistence flags (`DMUS_IO_INST_*`, `DMUS_SEGIOF_*`, etc.), serialized `DMUS_IO_*` and `DSOUND_IO_*` structs.
- **Dependencies:** `windows.h`, `objbase.h`, `mmsystem.h`, DirectSound types in later structs.
- **Integration role:** Parser/serializer contract for loader and object implementations (`IDirectMusicLoader`, segment/style/chord/script/container objects).
- **Risks:** Binary persistence compatibility is fragile; packing changes (`#pragma pack(2)` blocks) and flexible-tail arrays (`[1]`) are common failure points.
- **Study notes:** Prioritize understanding chunk IDs used by active object loaders in this repo; many IDs exist for completeness.

## FILE: `sources/gaming/wine/include/dmusici.h`
- **Purpose:** High-level DirectMusic performance API: loaders, segments, styles, script, composition, audio paths, graph/tool messaging.
- **Important symbols/configuration:** Huge CLSID/IID catalog, `DMUS_PMSG` family, object descriptors (`DMUS_OBJECTDESC`), timing/compose/play flags (`DMUS_SEGF_*`, `DMUS_COMPOSEF_*`, `DMUS_PMSGF_*`), key interfaces (`IDirectMusicPerformance8`, `IDirectMusicSegment8`, `IDirectMusicLoader8`, `IDirectMusicStyle8`, etc.).
- **Dependencies:** `dmusicc.h` and `dmplugin.h`, COM/OLE/MM headers.
- **Integration role:** Main orchestration API above core ports/synth; coordinates playback scheduling, object loading, parameter routing, and tool graph processing.
- **Risks:** Extremely broad API surface; versioned interfaces must match exactly. C macro block for `IDirectMusicScript` appears misnamed (`IDirectMusicPatternTrack_*` macros), a likely C-callsite hazard.
- **Study notes:** Follow end-to-end flow with `IDirectMusicPerformance8::InitAudio`, `PlaySegmentEx`, notification handling, and parameter resolution.

## FILE: `sources/gaming/wine/include/dmusics.h`
- **Purpose:** Defines DirectMusic software synth and synth-sink interfaces plus related GUIDs.
- **Important symbols/configuration:** `IID_IDirectMusicSynth`, `IID_IDirectMusicSynth8`, `IID_IDirectMusicSynthSink`, `DMUS_VOICE_STATE`, `REFRESH_F_LASTBUFFER`, interfaces for open/close/download/render/voice control/bus assignment.
- **Dependencies:** `dmusicc.h` (port/synth stats/caps structs, timing types).
- **Integration role:** Backend synth contract used by DirectMusic ports and sink implementations.
- **Risks:** Real-time methods (`PlayBuffer`, `Render`, `PlayVoice`) are sensitive to timing and thread context; download/unload ownership callbacks can leak or free incorrectly.
- **Study notes:** Track how sink clock conversion (`SampleToRefTime`/`RefTimeToSample`) aligns with performance timing APIs.

## FILE: `sources/gaming/wine/include/docobj.idl`
- **Purpose:** OLE document/view/command/print interface definitions used by DocObject hosting and browser-style command routing.
- **Important symbols/configuration:** `IOleDocument`, `IOleDocumentView`, `IEnumOleDocumentViews`, `IOleCommandTarget`, `IContinueCallback`, `IPrint`; extensive `OLECMDID`/`OLECMDF` enums and command error macros.
- **Dependencies:** `ocidl.idl`, `objidl.idl`, `oleidl.idl`, `oaidl.idl`, `servprov.idl`.
- **Integration role:** COM contracts for embedding document servers, command dispatch, and printing in host containers.
- **Risks:** Remote/local dual methods (`Next`/`RemoteNext`, `Print`/`RemotePrint`) require strict marshaling consistency.
- **Study notes:** Command-group GUID + `QueryStatus/Exec` behavior is key for host interoperability.

## FILE: `sources/gaming/wine/include/docobjectservice.idl`
- **Purpose:** Internal/local DocObject service interface for mshtml navigation/document event signaling.
- **Important symbols/configuration:** `IDocObjectService` with methods like `FireBeforeNavigate2`, `FireDocumentComplete`, `GetPendingUrl`, `IsErrorUrl`.
- **Dependencies:** `objidl.idl`, `mshtml.idl`; uses `IDispatch`, `IHTMLWindow2`, `IHTMLElement`, `BSTR`.
- **Integration role:** Event bridge between HTML document engine and container/service layer.
- **Risks:** Marked `local`; not for cross-process marshaling. Caller must manage BSTR and event sequencing correctly.
- **Study notes:** Useful to trace navigation lifecycle callbacks and cancellation semantics.

## FILE: `sources/gaming/wine/include/documenttarget.idl`
- **Purpose:** Defines Print Document Package Target COM APIs (XPS/OpenXPS job target creation and status events).
- **Important symbols/configuration:** `IPrintDocumentPackageTarget`, `IPrintDocumentPackageTargetFactory`, `IPrintDocumentPackageStatusEvent`, `PrintDocumentPackageStatus`, `PrintDocumentPackageCompletion`, library `PrintDocumentTargetLib`, target GUIDs (`ID_DOCUMENTPACKAGETARGET_*`).
- **Dependencies:** `oaidl.idl`; `IStream`, `IDispatch`, Automation-compatible types.
- **Integration role:** Printing pipeline abstraction for creating package targets per print job and reporting status.
- **Risks:** Event/callback consumers must handle asynchronous completion/error states and HRESULT package status fields.
- **Study notes:** Distinguish package target type negotiation (`GetPackageTargetTypes`) from actual target acquisition (`GetPackageTarget`).

## FILE: `sources/gaming/wine/include/downloadmgr.idl`
- **Purpose:** Declares `IDownloadManager` hook interface used to customize URL/moniker download handling.
- **Important symbols/configuration:** Single method `Download()` with moniker/bind context/bind flags/info/headers/redirection/codepage inputs.
- **Dependencies:** `unknwn.idl`, `ocidl.idl`, `oleidl.idl`, `oaidl.idl`; bind-related COM types.
- **Integration role:** Container/host interception point for browser-style resource downloads.
- **Risks:** `local` interface implies in-proc usage assumptions; incorrect bind-info handling can break navigation/download flows.
- **Study notes:** Correlate with URL moniker binding code paths and header/redirection propagation.

## FILE: `sources/gaming/wine/include/dpaddr.h`
- **Purpose:** DirectPlay8 address construction/parsing API definitions and canonical key/value constants for provider URLs/components.
- **Important symbols/configuration:** Data type constants (`DPNA_DATATYPE_*`), separator/escape chars, ANSI+Unicode key strings (`DPNA_KEY_*`), provider values (`IP`, `IPX`, `MODEM`, `SERIAL`), `CLSID_DirectPlay8Address`, interfaces `IDirectPlay8Address` and `IDirectPlay8AddressIP`, `DirectPlay8AddressCreate`.
- **Dependencies:** `ole2.h`, `dplay8.h`, optional `sockaddr` forward typedef if Winsock header absent.
- **Integration role:** Shared address object for DirectPlay session discovery/connection setup and legacy address conversion.
- **Risks:** URL escaping/component parsing is fragile; C interface macro definitions for `IDirectPlay8AddressIP` appear to omit passing `p` (`THIS`) in vtable calls, which is dangerous for C/CINTERFACE consumers.
- **Study notes:** Verify parity between ANSI/Unicode URL builders and component getters; test round-trip `BuildFromURL*` <-> `GetURL*`.

