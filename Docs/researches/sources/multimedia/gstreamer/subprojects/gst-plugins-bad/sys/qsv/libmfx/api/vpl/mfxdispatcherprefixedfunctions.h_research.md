# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/api/vpl/mfxdispatcherprefixedfunctions.h

Source group: `group-024592-e496f2997f6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/api/vpl/mfx.h`
- **Purpose:** Umbrella include for oneVPL C API headers in this tree.
- **Important symbols/config:** Pulls core (`mfxdefs.h`, `mfxcommon.h`, `mfxstructures.h`), dispatcher/session/video APIs, codec/domain extensions (`mfxbrc.h`, `mfxmvc.h`, `mfxpcp.h`, `mfxvp8.h`, `mfxjpeg.h`), and surface pool API. `mfxencodestats.h` is gated by `ONEVPL_EXPERIMENTAL`.
- **Dependencies:** Purely header aggregation; depends on include guards and correct include ordering of child headers.
- **Integration role:** Main entry point when consumers want broad API access without per-header curation.
- **Risks/study notes:** End comment says `__MFXDEFS_H__` while guard is `__MFX_H__` (comment-only mismatch). Inclusion can be heavy; selective includes may reduce compile time.

## FILE: `.../mfxadapter.h`
- **Purpose:** Legacy adapter discovery/selection API.
- **Important symbols/config:** `MFXQueryAdapters`, `MFXQueryAdaptersDecode`, `MFXQueryAdaptersNumber`; all `MFX_DEPRECATED` (deprecated in API 2.9).
- **Dependencies:** Uses `mfxComponentInfo`, `mfxAdaptersInfo`, `mfxBitstream` from `mfxstructures.h`.
- **Integration role:** Old path for choosing GPU adapters based on workload/bitstream.
- **Risks/study notes:** Migration path is dispatcher filtering (`MFXEnumImplementations` + `MFXSetConfigFilterProperty`). Caller must preallocate output storage and handle `MFX_WRN_OUT_OF_RANGE`.

## FILE: `.../mfxbrc.h`
- **Purpose:** External bitrate control (ExtBRC) contract for encoder integration.
- **Important symbols/config:** `MFX_EXTBUFF_BRC`; structs `mfxBRCFrameParam`, `mfxBRCFrameCtrl`, `mfxBRCFrameStatus`, callback container `mfxExtBRC`; status enum `MFX_BRC_*`.
- **Dependencies:** Needs `mfxVideoParam`, `mfxExtBuffer`, frame type enums from broader API.
- **Integration role:** Application/plugin can override native encoder BRC when `mfxExtCodingOption2::ExtBRC` is enabled.
- **Risks/study notes:** ABI-sensitive packed structs with pointers and callback signatures; lifecycle correctness (`Init/Reset/Close`) and async-safe state handling are critical. Typo-like field `MaxNumRepak` likely intentional ABI legacy.

## FILE: `.../mfxcamera.h`
- **Purpose:** Experimental camera raw-processing/VPP control buffers.
- **Important symbols/config:** Entire file under `ONEVPL_EXPERIMENTAL`; many `MFX_EXTBUF_CAM_*` IDs and tuning structs (white balance, denoise, vignette map, 3DLUT, lens distortion, gamma, etc.).
- **Dependencies:** Builds on `mfxExtBuffer`, VPP init path (`mfxVideoParam`/ExtParam attachment).
- **Integration role:** Supplies camera ISP-like filter controls and capability signaling through VPP description.
- **Risks/study notes:** Pointer-bearing payloads (`CorrectionMap`, LUT tables, segments) require strict lifetime/alignment/size handling. Experimental gate means API instability risk across versions.

## FILE: `.../mfxcommon.h`
- **Purpose:** Shared foundational API types for sessions, bitstreams, implementation descriptions, capabilities.
- **Important symbols/config:** `MFX_MAKEFOURCC`, `mfxExtBuffer`, `mfxBitstream`, `mfxInitParam`, `mfxInitializationParam`, impl/accel enums, `mfxImplDescription` family, resource types, pool policy descriptors.
- **Dependencies:** Depends on primitive/type macros from `mfxdefs.h`.
- **Integration role:** Core data model used by dispatcher, session init, codec query, memory/acceleration selection.
- **Risks/study notes:** Large ABI surface with nested pointer graphs; consumers must observe struct version fields and zero reserved fields. Many legacy/deprecated paths coexist with 2.x dispatcher model.

## FILE: `.../mfxdefs.h`
- **Purpose:** Lowest-level definitions: API version macros, packing/calling conventions, primitive typedefs, status codes, variant typing.
- **Important symbols/config:** `MFX_VERSION_MAJOR/MINOR`, `MFX_VERSION`, packing macros (`MFX_PACK_BEGIN_*`), `MFX_CDECL`, deprecation macros, `mfxStatus` enum, `mfxVariant`, `mfxStructVersion`.
- **Dependencies:** Compiler/OS preprocessor environment controls ABI packing and attributes.
- **Integration role:** Base ABI contract all other headers rely on.
- **Risks/study notes:** Platform packing branches are critical; mismatch can corrupt binary compatibility. `MFX_DISPATCHER_EXPOSED_PREFIX` optionally remaps public names via prefixed-function header.

## FILE: `.../mfxdispatcher.h`
- **Purpose:** oneVPL 2.x dispatcher API: load runtime, filter implementations, enumerate capabilities, create session.
- **Important symbols/config:** `MFXLoad/MFXUnload`, `MFXCreateConfig`, `MFXSetConfigFilterProperty`, `MFXEnumImplementations`, `MFXCreateSession`, `MFXDispReleaseImplDescription`; helper property macros.
- **Dependencies:** Uses `mfxVariant`, `mfxImplCapsDeliveryFormat`, `mfxSession`.
- **Integration role:** Primary modern replacement for legacy `MFXInit*` and legacy adapter APIs.
- **Risks/study notes:** Property semantics are non-intuitive: repeated calls on same config overwrite/delete prior property per docs. Must release enum’d descriptors via dispatcher release API to avoid leaks.

## FILE: `.../mfxdispatcherprefixedfunctions.h`
- **Purpose:** Macro remapping of public API names to `disp_`-prefixed symbols.
- **Important symbols/config:** Extensive `#define MFX... disp_MFX...` mappings across API 1.x/2.x and audio/video families.
- **Dependencies:** Activated by `MFX_DISPATCHER_EXPOSED_PREFIX` include path in `mfxdefs.h`.
- **Integration role:** Prevents symbol collisions / enables dispatcher-exposed prefixed linkage model.
- **Risks/study notes:** Pure preprocessor remap can surprise tooling and debugging; include-order sensitivity matters.

## FILE: `.../mfxencodestats.h`
- **Purpose:** Experimental encode-statistics output model (block/slice/tile/frame granular telemetry).
- **Important symbols/config:** `ONEVPL_EXPERIMENTAL` gate; stats level flags `MFX_ENCODESTATS_LEVEL_*`; detailed structs for H.264 MB and H.265 CTU/CU; `mfxEncodeStatsContainer` with ref-count + sync methods; `mfxExtEncodeStatsOutput`.
- **Dependencies:** Depends on `mfxRefInterface` from `mfxcommon.h`, plus codec/frame structs.
- **Integration role:** Ext buffer attached to output bitstream to request structured analytics from encoder pipeline.
- **Risks/study notes:** Very heavy, pointer-rich output; synchronization split (`SynchronizeStatistics` vs `SynchronizeBitstream`) must be used correctly. Experimental status + large reserved regions suggest evolving ABI.

## FILE: `.../mfximplcaps.h`
- **Purpose:** Legacy-style global capability query/release API.
- **Important symbols/config:** `MFXQueryImplsDescription(format, num_impls)` returns handle array; `MFXReleaseImplDescription(hdl)` releases handles.
- **Dependencies:** Uses `mfxImplCapsDeliveryFormat` and handle types.
- **Integration role:** Capability discovery path (distinct from loader-bound enumeration API in `mfxdispatcher.h`).
- **Risks/study notes:** Ownership semantics are unusual (implementation tracks handle releases and frees array when last released); easy leak/double-release risk if not disciplined.

## FILE: `.../mfxjpeg.h`
- **Purpose:** JPEG-specific constants and ext buffers.
- **Important symbols/config:** `MFX_CODEC_JPEG`, `MFX_PROFILE_JPEG_BASELINE`, rotation enum, ext buffer IDs `MFX_EXTBUFF_JPEG_QT` and `MFX_EXTBUFF_JPEG_HUFFMAN`, plus quant/huffman table structs.
- **Dependencies:** Uses core ext-buffer and packing types.
- **Integration role:** Enables custom JPEG table injection during encode and format interpretation during decode.
- **Risks/study notes:** Table-count semantics are nuanced (component-table fallback rules); incorrect table counts/content can create non-compliant streams.

## FILE: `.../mfxmvc.h`
- **Purpose:** MVC (multiview AVC) profile and metadata extension definitions.
- **Important symbols/config:** MVC profiles, ext buffer IDs for sequence description and target views; structs `mfxMVCViewDependency`, `mfxMVCOperationPoint`, `mfxExtMVCSeqDesc`, `mfxExtMVCTargetViews`.
- **Dependencies:** Uses `mfxExtBuffer`, pointer arrays, MVC/H.264 semantics.
- **Integration role:** Carries multiview dependency graph and decode target-view selection.
- **Risks/study notes:** Documentation/code mismatch to watch: buffer ID name in comments (`MFX_EXTBUFF_MVC_SEQUENCE_DESCRIPTION`) differs from enum symbol (`MFX_EXTBUFF_MVC_SEQ_DESC`).

## FILE: `.../mfxpcp.h`
- **Purpose:** Common Encryption (CENC) / protected-content metadata hooks.
- **Important symbols/config:** Protection enums for Widevine schemes; ext buffer ID `MFX_EXTBUFF_CENC_PARAM`; struct `mfxExtCencParam` with `StatusReportIndex`.
- **Dependencies:** Ext-buffer attachment to `mfxBitstream` at runtime.
- **Integration role:** Allows app to pass decryption status report index through decode/processing pipeline.
- **Risks/study notes:** Minimal control surface; correctness depends on external DRM/decryption flow not described here.

## FILE: `.../mfxsession.h`
- **Purpose:** Session lifecycle and control APIs.
- **Important symbols/config:** `mfxSession` handle; legacy init (`MFXInit`, `MFXInitEx`, deprecated), modern runtime init entry (`MFXInitialize`), `MFXClose`, query/version, session join/disjoin/clone, priority APIs.
- **Dependencies:** Requires common types and init parameter structs.
- **Integration role:** Central ownership boundary for all component instances and shared scheduling.
- **Risks/study notes:** Mixed legacy+modern paths can confuse integration; join/disjoin have execution-state constraints and undefined-behavior edges if misused.

## FILE: `.../mfxsurfacepool.h`
- **Purpose:** Surface-pool policy and interface API for internal allocation control.
- **Important symbols/config:** `MFX_GUID_SURFACE_POOL`; `mfxExtAllocationHints` (policy, preallocate, delta, wait, VPP pool type); `mfxSurfacePoolInterface` with ref-counting and pool-size/policy methods.
- **Dependencies:** Builds on ext-buffer model and `mfxPoolAllocationPolicy` from common definitions.
- **Integration role:** Fine-grained runtime memory behavior tuning for `GetSurfaceFor*` and decode/VPP paths.
- **Risks/study notes:** Contract requires matching `SetNumSurfaces`/`RevokeSurfaces` counts to avoid stalls; policy-specific warning statuses must be handled.

## FILE: `.../mfxvideo++.h`
- **Purpose:** C++ wrapper classes over C API session/encode/decode/VPP/decode+VPP functions.
- **Important symbols/config:** Abstract base interfaces + concrete wrappers (`MFXVideoSession`, `MFXVideoENCODE`, `MFXVideoDECODE`, `MFXVideoVPP`, `MFXVideoDECODE_VPP`). Optional dispatcher-backed init path when `MFXVIDEO_CPP_ENABLE_MFXLOAD` is defined.
- **Dependencies:** Uses either `vpl/mfx.h` (dispatcher path) or `mfxvideo.h` (legacy path).
- **Integration role:** Convenience/RAII-ish interface for C++ applications, including filter creation via `MFXSetConfigFilterProperty` in `InitSession`.
- **Risks/study notes:** Destructors call `Close()` unconditionally; callers must avoid double-close assumptions on component lifetime. `InitSession` encodes nontrivial adapter/accel mapping behavior that may differ from legacy expectations.

## FILE: `.../mfxvideo.h`
- **Purpose:** Main C API for core, memory surfaces, ENCODE/DECODE/VPP operations, and combined DECODE+VPP channel mode.
- **Important symbols/config:** External allocator contract (`mfxFrameAllocator`), `MFXVideoCORE_*`, `MFXMemory_GetSurfaceFor*`, full ENCODE/DECODE/VPP lifecycle/query/async calls, `MFXVideoDECODE_VPP_*` APIs and aliases.
- **Dependencies:** Relies heavily on types from `mfxsession.h` + `mfxstructures.h`.
- **Integration role:** Primary operational API used by runtime components in this QSV stack.
- **Risks/study notes:** Async contract is subtle (`MFX_ERR_MORE_*`, drain rules, busy/retry patterns). Internal-allocation and external-allocation modes coexist; misuse of surface ownership/release can deadlock pipelines.

## FILE: `.../mfxvp8.h`
- **Purpose:** VP8 codec identifiers and encoder option extension.
- **Important symbols/config:** `MFX_CODEC_VP8`, VP8 profile IDs, ext buffer ID `MFX_EXTBUFF_VP8_CODING_OPTION`, struct `mfxExtVP8CodingOption`.
- **Dependencies:** Ext-buffer attachment to `mfxVideoParam` for encode init.
- **Integration role:** Exposes VP8-specific knobs (segmentation, loop filter deltas, IVF header writing).
- **Risks/study notes:** Many fields are codec-bitstream specific; invalid combinations can degrade compatibility or violate expected container/bitstream behavior.

