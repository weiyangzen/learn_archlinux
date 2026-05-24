# Research: sources/gaming/wine/include/mfmediaengine.idl

Source group: `group-019938-bd1d097db40c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/mferror.h`
- **Purpose:** Declares Media Foundation (`MF`) facility code and a large catalog of `HRESULT`/status constants used across MF components.
- **Important symbols/config:** `FACILITY_MF`; hundreds of `MF_E_*`, `MF_S_*`, `MF_I_*` values; final DOM-style error constants (`MF_INDEX_SIZE_ERR`, `MF_TYPE_ERR`, etc.).
- **Dependencies:** Relies on `_HRESULT_TYPEDEF_` from Win32 headers.
- **Integration role:** Shared error contract for MF IDL/headers (`mfidl`, `mfreadwrite`, `mfmediaengine`, transforms, source/sink code paths).
- **Risks:** Numeric parity with Windows is critical; any mismatch breaks app error handling. Mixed success/info/error namespaces increase chance of wrong severity checks.
- **Study notes:** Group by subsystem when reading (topology, network, DRM, clock, transcode, capture) to map to call paths faster.

## `sources/gaming/wine/include/mfidl.idl`
- **Purpose:** Core Media Foundation COM interface/type definitions (sessions, topology, clocks, sources/sinks, quality, work queues, service GUIDs, factory APIs).
- **Important symbols/config:** `IMFMediaSession`, `IMFTopology*`, `IMFSourceResolver`, `IMFMediaSource`, `IMFMediaSink`, `IMFWorkQueueServices*`; many `MFCreate*` function declarations; large GUID/property key surface.
- **Dependencies:** Imports `mfobjects.idl` and `mftransform.idl`; depends on COM, PROPVARIANT, async callback/event model, and attribute system.
- **Integration role:** Central contract layer tying Media Foundation object graph together; other MF headers extend this baseline.
- **Risks:** Very large ABI surface; `local`/`call_as` marshalling paths are easy to implement incorrectly. Typo-like identifiers (for example `GetPlaftormWorkQueueMMCSSClass`, `UpdateTopology([in] MFSequencerElementId od, ...)`) may be compatibility artifacts and must be treated carefully.
- **Study notes:** Learn in vertical slices: source resolution -> presentation descriptors -> topology -> session control -> sink/rendering -> work-queue/QoS.

## `sources/gaming/wine/include/mfmediaengine.idl`
- **Purpose:** Defines HTML5-like Media Engine COM API, MSE/EME extensions, events, and class factories.
- **Important symbols/config:** `IMFMediaEngine`, `IMFMediaEngineEx`, `IMFMediaEngineClassFactory*`, `IMFMediaSourceExtension`, `IMFMediaKeys`; enums for network/ready/event/error states; many engine attribute GUIDs.
- **Dependencies:** Imports `mfidl.idl`; inherits MF types (`IMFByteStream`, `MFARGB`, `MF3DVideoOutputType`, attributes/events).
- **Integration role:** Higher-level playback facade over MF pipelines for browser/app scenarios, including DRM and source-buffer flows.
- **Risks:** Event sequencing/state-machine correctness is crucial; DRM/EME callbacks and source-buffer lifecycle are failure-prone. `local` interfaces imply in-proc assumptions.
- **Study notes:** Map methods to HTML media concepts (`load`, `play`, `seek`, buffered ranges, source buffers) for easier behavioral validation.

## `sources/gaming/wine/include/mfobjects.idl`
- **Purpose:** Foundational MF object model: attributes, samples/buffers, media types, async primitives, events, byte streams, activation, collections, DXGI device manager.
- **Important symbols/config:** `IMFAttributes`, `IMFSample`, `IMFMediaBuffer`, `IMFMediaType`, `IMFAsyncResult/Callback`, `IMFMediaEventGenerator`, `IMFByteStream`, `IMFActivate`.
- **Dependencies:** Imports `unknwn.idl`, `propsys.idl`, `mediaobj.idl`; includes `<mmreg.h>`.
- **Integration role:** Base layer used by nearly all MF interfaces in other headers.
- **Risks:** Memory ownership rules (allocated strings/blobs, async state objects) and marshalling of `PROPVARIANT`/blob data are common bug sources.
- **Study notes:** Treat `IMFAttributes` as the cross-cutting key/value bus; many higher-level behaviors are attribute-driven.

## `sources/gaming/wine/include/mfplay.idl`
- **Purpose:** Defines MFPlay convenience player API and callback/event structures.
- **Important symbols/config:** `IMFPMediaPlayer`, `IMFPMediaItem`, `IMFPMediaPlayerCallback`, `MFP_EVENT_*` structs/enums, `MFPCreateMediaPlayer`.
- **Dependencies:** Imports `unknwn.idl`, `propsys.idl`, `evr.idl`; references MF event/media types.
- **Integration role:** Simplified playback wrapper over MF session/source/sink machinery for app-level media player usage.
- **Risks:** Event-cast helper macros look fragile (`__MFP_CAST_EVENT` uses `Tag` token), so header correctness/compatibility should be verified. Callback threading and state transitions can race.
- **Study notes:** Compare MFPlay operations (`SetMediaItem`, `Play`, `SetPosition`) to equivalent lower-level MF session calls.

## `sources/gaming/wine/include/mfreadwrite.idl`
- **Purpose:** Source Reader / Sink Writer API definitions for simplified ingest/transcode/output pipelines.
- **Important symbols/config:** `IMFSourceReader(Ex)`, `IMFSinkWriter(Ex)`, callback interfaces, stream-index constants (`MF_SOURCE_READER_*`, `MF_SINK_WRITER_*`), attribute GUIDs, `MF_SINK_WRITER_STATISTICS`.
- **Dependencies:** Imports `mfobjects.idl`, `mftransform.idl`; depends on MF media types, samples, transforms, and events.
- **Integration role:** Convenience abstraction above media source/sink and transform plumbing; commonly used in capture and transcode apps.
- **Risks:** Stream-selection/index sentinel constants are easy to misuse; async callbacks plus transform insertion/removal can create ordering bugs.
- **Study notes:** Track lifecycle strictly: create -> configure stream types -> begin -> read/write loop -> flush/finalize.

## `sources/gaming/wine/include/mftransform.idl`
- **Purpose:** Defines Media Foundation Transform (MFT) COM contract and related stream/message/attribute constants.
- **Important symbols/config:** `IMFTransform`, `MFT_MESSAGE_TYPE`, input/output stream info structs, output buffer struct, large set of MFT/MF_SA GUID attributes, `MFCreateTransformActivate`.
- **Dependencies:** Imports `mfobjects.idl`; relies on samples, events, media types, attributes.
- **Integration role:** Core codec/effect processing interface used by topology resolution and source-reader/sink-writer transform chains.
- **Risks:** Negotiation semantics (`SetInputType`/`SetOutputType` test-only vs commit), stream IDs, and `ProcessInput`/`ProcessOutput` contract are strict; easy to deadlock or return wrong status flags.
- **Study notes:** Build a mental model of pull/push behavior: accept input -> internal queue -> output readiness/status flags.

## `sources/gaming/wine/include/mgmtapi.h`
- **Purpose:** Minimal SNMP management API placeholder header.
- **Important symbols/config:** `LPSNMP_MGR_SESSION` typedef to opaque `void *`.
- **Dependencies:** None shown beyond C types.
- **Integration role:** Compatibility shim so code can compile against expected Windows SNMP session type.
- **Risks:** Incomplete surface; consumers needing real mgmtapi functions will fail at link/runtime unless implemented elsewhere.
- **Study notes:** Treat as a stub marker, not a functional API definition.

## `sources/gaming/wine/include/midles.h`
- **Purpose:** RPC NDR serialization/pickling service definitions (MES handles, callbacks, encode/decode entry points).
- **Important symbols/config:** `MIDL_ES_MESSAGE`, `MIDL_ES_HANDLE`, `MIDL_TYPE_PICKLING_INFO`, `Mes*` handle APIs, `NdrMes*` encode/decode helpers.
- **Dependencies:** Includes `rpcndr.h`; depends on RPC runtime types (`MIDL_STUB_MESSAGE`, `RPC_SYNTAX_IDENTIFIER`, `MIDL_STUB_DESC`).
- **Integration role:** Low-level RPC marshalling support for custom encoding/decoding workflows.
- **Risks:** Function-name typo `NdrMesProcEncodeDeocde2` appears in declaration; could be intentional ABI legacy but is a sharp edge. Buffer ownership and callback contracts are easy to violate.
- **Study notes:** Separate incremental/fixed/dynamic handle styles first, then map each to its reset/create/free lifecycle.

## `sources/gaming/wine/include/mimeinfo.idl`
- **Purpose:** Small COM interface for MIME-type to CLSID mapping.
- **Important symbols/config:** `IMimeInfo::GetMimeCLSIDMapping`, `SID_IMimeInfo`.
- **Dependencies:** Imports `objidl.idl`.
- **Integration role:** Lookup service used by MIME/OLE components to resolve handlers from MIME strings.
- **Risks:** Returns pointer arrays; allocation/ownership conventions must match implementation expectations.
- **Study notes:** Useful as a narrow adapter surface; pair with `mimeole.idl` for broader MIME system context.

## `sources/gaming/wine/include/mimeole.idl`
- **Purpose:** Large legacy MIMEOLE type library: MIME message tree/body/property/address/security COM APIs plus many helper exports.
- **Important symbols/config:** Core interfaces `IMimeMessage`, `IMimeMessageTree`, `IMimeBody`, `IMimePropertySet`, `IMimeAddressTable`, `IMimeSecurity`, `IMimeInternational`; many MIME error codes, property IDs, option IDs, CLSIDs, and C exports (`MimeOle*`, `MimeEdit*`).
- **Dependencies:** Imports `ocidl.idl`, `objidl.idl`, `propidl.idl`; heavy COM, streams, monikers, PROPVARIANT, charset/crypto integration.
- **Integration role:** Full MIME parsing/composition and related tooling compatibility layer (mail/news/MHTML workflows).
- **Risks:** Very broad and legacy-rich ABI; many placeholder interfaces marked `FIXME` indicate partial coverage risk. Security/certificate handling paths are high-risk for correctness and safety.
- **Study notes:** Start from `IMimePropertySet` + `IMimeMessageTree` basics, then layer body handling, addressing, and security; treat `cpp_quote` constants as essential behavior contracts.

