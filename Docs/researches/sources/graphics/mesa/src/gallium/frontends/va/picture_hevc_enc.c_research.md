# Research: sources/graphics/mesa/src/gallium/frontends/va/picture_hevc_enc.c

Source group: `group-021212-5df6a615d727`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/frontends/va/picture_hevc.c`
- **Purpose:** HEVC decode-side VA buffer translation into `pipe_h265_picture_desc`, plus limited slice-header parsing to resolve long-term reference ordering.
- **Important symbols/config:** `vlVaHandlePictureParameterBufferHEVC`, `vlVaHandleIQMatrixBufferHEVC`, `vlVaHandleSliceParameterBufferHEVC`, `vlVaDecoderHEVCBitstreamHeader`, `vlVaSortRefPicSet`, `RefPicSet*`, `LtCurrDone`.
- **Dependencies:** `vl_rbsp`/`vl_vlc` bit parsers, `util_qsort_r`, z-scan tables, `vlVaGetReferenceFrame`, `va_private.h` descriptor layout.
- **Integration role:** Runs during decode `RenderPicture` handling; populates SPS/PPS/slice/reference state consumed by Gallium HEVC decoder.
- **Risks:** Heavy reliance on asserts and trusted bitstream structure; partial parser has many early returns (state may remain partially inferred); fixed-size ref/slice arrays can truncate input (warn-once behavior).
- **Study notes:** Trace `LtCurrDone` transitions and how `RefPicList` + parsed LTR info merge into final `RefPicSetLtCurr`.

### `sources/graphics/mesa/src/gallium/frontends/va/picture_hevc_enc.c`
- **Purpose:** HEVC encode-side VA parameter ingestion, DPB management, RC/misc handling, and packed-header parsing (VPS/SPS/PPS/slice/SEI).
- **Important symbols/config:** `vlVaHandleVAEncPictureParameterBufferTypeHEVC`, `vlVaHandleVAEncSliceParameterBufferTypeHEVC`, `vlVaHandleVAEncSequenceParameterBufferTypeHEVC`, `vlVaHandleVAEncPackedHeaderDataBufferTypeHEVC`, `vlVaDpbIndex`, `parseEnc*` helpers, SEI payload IDs 137/144.
- **Dependencies:** handle table lookups, Gallium encode desc structs (`h265enc.*`), hash table frame index mapping, `vl_rbsp` parser.
- **Integration role:** Main frontend bridge from VA-API encode controls to backend `pipe_h265_enc_picture_desc`.
- **Risks:** DPB eviction/reuse logic is stateful and subtle; first-slice-only logic can hide mismatched later-slice params; packed-header parser assumes valid Annex-B framing and supported NAL/profile combinations.
- **Study notes:** Compare DPB lifecycle with H264/AV1 enc implementations; inspect `frame_idx` hash lifetime/cleanup.

### `sources/graphics/mesa/src/gallium/frontends/va/picture_mjpeg.c`
- **Purpose:** MJPEG decode parameter mapping and synthetic JPEG header construction for slice payload consumption.
- **Important symbols/config:** `vlVaHandlePictureParameterBufferMJPEG`, `vlVaHandleIQMatrixBufferMJPEG`, `vlVaHandleHuffmanTableBufferType`, `vlVaHandleSliceParameterBufferMJPEG`, `vlVaGetJpegSliceHeader`, `MAX_MJPEG_SLICE_HEADER_SIZE`.
- **Dependencies:** VA JPEG baseline structs, endian swap helpers, `va_private.h` MJPEG desc fields.
- **Integration role:** Builds complete JPEG header segments (SOI/DQT/DHT/DRI/SOF/SOS) from VA-side tables/params.
- **Risks:** Buffer-size safety mostly via constants/asserts; Huffman length assumptions validated only by asserts; version-gated crop handling may diverge across VA versions.
- **Study notes:** Verify segment length calculations and component/table count assumptions against JPEG baseline constraints.

### `sources/graphics/mesa/src/gallium/frontends/va/picture_mpeg12.c`
- **Purpose:** MPEG-1/2 decode parameter ingestion and quant matrix preparation.
- **Important symbols/config:** `reverse_inverse_zscan[]`, `vlVaHandlePictureParameterBufferMPEG12`, `vlVaHandleIQMatrixBufferMPEG12`, `vlVaHandleSliceParameterBufferMPEG12`.
- **Dependencies:** VA MPEG2 picture/IQ/slice buffers; `vlVaGetReferenceFrame`.
- **Integration role:** Fills `pipe_mpeg12_picture_desc` and slice count used by backend decoder.
- **Risks:** Uses static temp quant matrices (shared storage); minimal runtime validation besides asserts.
- **Study notes:** Confirm backend copies matrix data immediately (static buffer reuse concern).

### `sources/graphics/mesa/src/gallium/frontends/va/picture_vc1.c`
- **Purpose:** VC-1 decode parameter mapping and slice counting.
- **Important symbols/config:** `vlVaHandlePictureParameterBufferVC1`, `vlVaHandleSliceParameterBufferVC1`, many `picture_fields/sequence_fields/...` bit transfers.
- **Dependencies:** VA VC1 buffer structs, reference surface lookup.
- **Integration role:** Populates `pipe_vc1_picture_desc` per picture before decode submit.
- **Risks:** Mostly direct field mapping; inconsistent/invalid upstream flags are not deeply validated.
- **Study notes:** Useful as a straightforward “bitfield mapping” reference compared with more complex codecs.

### `sources/graphics/mesa/src/gallium/frontends/va/picture_vp9.c`
- **Purpose:** VP9 decode parameter mapping plus uncompressed-header parsing to fill deltas/segmentation details.
- **Important symbols/config:** `vlVaHandlePictureParameterBufferVP9`, `vlVaHandleSliceParameterBufferVP9`, `vlVaDecoderVP9BitstreamHeader`, helpers `vp9_u/vp9_s`.
- **Dependencies:** `vl_vlc` bitreader, VA VP9 buffers, descriptor state in `context->desc.vp9`.
- **Integration role:** Combines VA picture/slice data with parsed header fields needed by backend decode logic.
- **Risks:** Parser accepts limited profile paths and can return early silently; slice list is bounded with warn-once truncation.
- **Study notes:** Follow how `frame_header_length_in_bytes` bounds parser input and how parsed segmentation fields interact with slice-provided segment params.

### `sources/graphics/mesa/src/gallium/frontends/va/postproc.c`
- **Purpose:** VA video processing (VPP) capability query + execution path (deinterlace, CSC, scaling, rotation/mirror, blend), including encode/bitstream preprocessing handoff.
- **Important symbols/config:** `vlVaQueryVideoProcPipelineCaps`, `vlVaQueryVideoProcFilters`, `vlVaQueryVideoProcFilterCaps`, `vlVaHandleVAProcPipelineParameterBufferType`, `vlVaPostProcCompositor`, `vlVaVidEngineBlit`, `vlVaApplyDeint`.
- **Dependencies:** Gallium pipe video params/caps, VL compositor + deinterlace filter APIs, surface/buffer handle table.
- **Integration role:** Core VAEntrypointVideoProc path; also prepares `context->proc.vpp` for encode/bitstream processing flows.
- **Risks:** Multiple fallback paths (video engine vs compositor) complicate behavior; unsupported filter types return unimplemented; color defaults and chroma siting fallbacks may differ from app expectations.
- **Study notes:** Track when path chooses decoder `process_frame` vs compositor, and how input/output color standards are normalized.

### `sources/graphics/mesa/src/gallium/frontends/va/subpicture.c`
- **Purpose:** Subpicture (overlay) API implementation and composition during `PutSurface`.
- **Important symbols/config:** `vlVaQuerySubpictureFormats` (BGRA only), `vlVaPutSubpictures`, `vlVaPutSurface`, `vlVaCreate/Destroy/Associate/DeassociateSubpicture`.
- **Dependencies:** sampler/texture upload (`texture_map`, `util_copy_rect`), VL compositor, winsys drawable import.
- **Integration role:** Overlays user-provided images onto rendered video surfaces in presentation path.
- **Risks:** `cliprects/number_cliprects` are not used in `vlVaPutSurface`; association lifecycle can leave NULL holes in dynarray; synchronization relies on driver/global mutex patterns.
- **Study notes:** Review coordinate transform math (`src_rect`/`dst_rect`/crop intersection) for scaling correctness.

### `sources/graphics/mesa/src/gallium/frontends/va/surface.c`
- **Purpose:** Surface creation/destruction, sync/status, attribute query, external memory import/export (DRM PRIME / Win32 handles), lazy allocation and flushing.
- **Important symbols/config:** `vlVaCreateSurfaces2`, `vlVaDestroySurfaces`, `_vlVaSyncSurface`, `vlVaQuerySurfaceAttributes`, `surface_from_external_memory`, `surface_from_prime`, `vlVaExportSurfaceHandle`, `vlVaHandleSurfaceAllocate`.
- **Dependencies:** pipe screen/video APIs, DRM/Win32 handle paths, VA surface attrib structs, VL video buffer helpers, handle table + mutex.
- **Integration role:** Central resource-management layer used by decode, encode, postproc, and interop flows.
- **Risks:** High branch complexity around memory types/planes/modifiers; import/export error paths must manage OS handles correctly; DPB cleanup on destroy is profile-dependent.
- **Study notes:** Map each `VASurfaceAttribMemoryType` path and confirm plane-count/modifier validation expectations.

### `sources/graphics/mesa/src/gallium/frontends/va/va_private.h`
- **Purpose:** Internal VA frontend contract: shared structs, conversion helpers, constants, and function declarations/stub gating.
- **Important symbols/config:** `vlVaDriver`, `vlVaContext`, `vlVaSurface`, `vlVaBuffer`; fourcc/profile conversion helpers; packed-header capability masks; codec feature gates via `VIDEO_CODEC_*` + `u_stub`.
- **Dependencies:** VA headers, Gallium pipe/video headers, VL compositor/CSC, util threading/dynarray/set.
- **Integration role:** Single cross-file definition hub for data flow and callable entry points in this frontend.
- **Risks:** Strong coupling via large mutable shared structs; several conversion helpers use `assert(0)` for unknown formats/profiles.
- **Study notes:** Use as the primary map for which `context->desc.*` fields each codec/postproc handler is expected to populate.

