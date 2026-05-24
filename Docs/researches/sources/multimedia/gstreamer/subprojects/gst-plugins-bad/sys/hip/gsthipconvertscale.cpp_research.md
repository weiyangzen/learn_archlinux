# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/gsthipconvertscale.cpp

Source group: `group-024568-f5bc8903e189`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/gsthipbasefilter.cpp`
- **Purpose:** Abstract `GstBaseTransform` base class for HIP video filters; centralizes HIP device/context lifecycle, caps tracking, and common query/meta behavior.
- **Important symbols/config:** `GstHipBaseFilterPrivate` (`device_id`, `vendor`, `in_caps`, `out_caps`, recursive lock), properties `device-id`/`vendor`, virtual hook `klass->set_info`, `before_transform` device-switch logic, `transform_meta` special-case for video-only meta tags.
- **Dependencies:** `gst/hip/gsthip.h` context/device helpers (`gst_hip_handle_set_context`, `gst_hip_ensure_element_data`), `GstVideoInfo`, `GstBaseTransform`.
- **Integration role:** Parent for HIP transform elements (notably convert/scale classes) to avoid duplicating HIP setup and renegotiation behavior.
- **Risks:** `before_transform` reuses cached caps and manually calls `set_caps`; correctness depends on caps cache validity. Device pointer is read outside lock in some paths.
- **Study notes:** Follow flow `set_context/start -> set_caps -> before_transform(reconfigure) -> query(context)` when debugging device mismatch issues.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/gsthipbasefilter.h`
- **Purpose:** Public type definitions/macros for `GstHipBaseFilter`.
- **Important symbols/config:** `GstHipBaseFilter` fields (`device`, `in_info`, `out_info`, `priv`) and class callback `set_info(...)`.
- **Dependencies:** GStreamer base/video + HIP device type.
- **Integration role:** Contract used by derived HIP transform elements.
- **Risks:** Base struct exposes runtime fields (`device`, `in_info`, `out_info`) to subclasses; misuse can bypass locking discipline.
- **Study notes:** `set_info` is the key extension point for subclasses.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/gsthipcompositor.cpp`
- **Purpose:** HIP-backed `GstVideoAggregator` compositor with per-pad positioning/scaling/alpha/blending.
- **Important symbols/config:**  
  `GstHipCompositorPad` properties (`xpos`, `ypos`, `width`, `height`, `alpha`, `operator`, `sizing-policy`), per-pad `GstHipConverter`, fallback HIP pool/upload path, compositor properties (`device-id`, `vendor`, `ignore-inactive-pads`), supported HIP-memory formats list.
- **Dependencies:** `GstVideoAggregator`, `GstHipConverter`, HIP memset/stream APIs, HIP buffer pool.
- **Integration role:** Multi-input GPU compositor element (`hipcompositor`) in plugin.
- **Risks:** Explicit `HipStreamSynchronize` per frame can reduce pipeline overlap. Upload fallback path may add copy overhead when inputs are not same-device HIP memory.
- **Study notes:** Key runtime path is `prepare_frame -> pad_setup_converter -> aggregate_frames`; pad config changes set `config_updated` and are lazily applied.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/gsthipcompositor.h`
- **Purpose:** Type declarations for compositor and compositor pad.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE` for `GstHipCompositorPad` and `GstHipCompositor`.
- **Dependencies:** GStreamer video aggregator APIs.
- **Integration role:** Public class exposure for plugin registration and type checks.
- **Risks:** None in header itself.
- **Study notes:** Implementation details intentionally hidden in `.cpp` private structs.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/gsthipconverter.cpp`
- **Purpose:** Core HIP conversion/scaling/blending engine used by compositor and convert/scale filters.
- **Important symbols/config:**  
  Global kernel caches (`g_ptx_table` + precompiled tables), `TextureFormat format_map`, color matrix builders (`gst_hip_*_matrix_unorm`), `ConstBuffer` pushed to kernels, runtime/precompiled module loading, optional unpack kernels for packed RGB formats.
- **Dependencies:** HIP runtime module APIs, GStreamer HIP memory/stream/event APIs, generated kernel sources (`converter.cu`, `converter-unpack.cu`), `gsthip-config.h` feature macros.
- **Integration role:** Shared worker object (`GstHipConverter`) instantiated per negotiated conversion path.
- **Risks:**  
  `PROP_ALPHA`/`PROP_BLEND` setters update constant buffer but not `priv->alpha`/`priv->blend` fields, so getters can return stale values.  
  Early return in `convert_frame` when dest size is invalid occurs after frame mapping, risking missing unmap cleanup in that path.  
  Runtime compilation fallback adds startup latency.
- **Study notes:** Debug by inspecting chosen kernel name (`sample_func + output format + vendor/device`) and whether precompiled vs RTC path was used.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/gsthipconverter.h`
- **Purpose:** Public API for converter object.
- **Important symbols/config:** `gst_hip_converter_new(...)`, `gst_hip_converter_convert_frame(...)`, object/type macros.
- **Dependencies:** `gst/hip/gsthip.h` and video types.
- **Integration role:** Internal reusable component across multiple HIP elements.
- **Risks:** API is low-level and assumes HIP buffers for conversion path; callers must ensure caps/device compatibility.
- **Study notes:** `config` parameter is accepted by constructor but currently only copied into internal structure.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/gsthipconvertscale.cpp`
- **Purpose:** Implements `hipconvertscale`, `hipconvert`, and `hipscale` on top of `GstHipBaseFilter` + `GstHipConverter`.
- **Important symbols/config:**  
  `GstHipBaseConvertPrivate` (`conv`, border state, orientation state machine), caps transform/fixate helpers (format scoring + DAR/PAR-preserving size fixation), allocation hooks, `set_info` passthrough decision, derived-element properties (`add-borders`, `video-direction`).
- **Dependencies:** Base transform negotiation machinery, video orientation/tag APIs, HIP converter.
- **Integration role:** Main single-input color convert + scaling family in HIP plugin.
- **Risks:** Complex fixation logic is easy to regress; many overflow/error branches. Minor code smell: duplicate `break` in `gst_hip_scale_get_property`.
- **Study notes:** Orientation uses `selected_method` vs `active_method`; `before_transform` forces `set_caps` when orientation changes without caps change.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/gsthipconvertscale.h`
- **Purpose:** Type declarations for abstract base convert plus three concrete elements.
- **Important symbols/config:** `GstHipBaseConvert` struct/macros, final types `GstHipConvertScale`, `GstHipConvert`, `GstHipScale`.
- **Dependencies:** `gsthipbasefilter.h`.
- **Integration role:** Shared header used by plugin registration and implementation units.
- **Risks:** Legacy-style cast macros (`G_TYPE_INSTANCE_GET_CLASS`) are older pattern but functional.
- **Study notes:** Autoptr cleanup is provided for base type.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/gsthipmemorycopy.cpp`
- **Purpose:** Generic memory transfer element base for HIP upload/download, including optional CUDA and GL interop paths.
- **Important symbols/config:**  
  Enums `TransferType`/`MemoryType`/`DeviceSearchType`, `GstHipMemoryCopyPrivate::Reset`, dynamic transfer-path selection in `set_caps`, device/context rebinding in `before_transform`, caps feature rewriting, allocation pool selection by memory feature, transfer backends (`system_copy`, CUDA device copy, GL interop copy).
- **Dependencies:** GStreamer HIP core, optional `gst-cuda` and `gst-hip-gl`, HIP/CUDA interop APIs, GL PBO path.
- **Integration role:** Base for concrete `hipupload` and `hipdownload` elements; bridge between system/HIP/CUDA/GL memory domains.
- **Risks:** On interop failures it falls back to system copy (functional but large performance drop). Dynamic device/context switching mid-stream is complex and prone to renegotiation edge cases.
- **Study notes:** Track `transfer_type` transitions and `search_type` when debugging unexpected copy path changes.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/gsthipmemorycopy.h`
- **Purpose:** Public type/API declarations for memory copy base and upload/download elements.
- **Important symbols/config:** `GstHipMemoryCopy`, final types `GstHipUpload`/`GstHipDownload`.
- **Dependencies:** `GstBaseTransform`, HIP types.
- **Integration role:** Header backing plugin element registration and class checks.
- **Risks:** None in header; behavior complexity is in `.cpp`.
- **Study notes:** No public transfer API beyond element usage in pipelines.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/meson.build`
- **Purpose:** Build definition for HIP plugin library and optional kernel precompilation.
- **Important symbols/config:** `hip_sources`, `extra_args` (`-DGST_USE_UNSTABLE_API`), options `hip-amd-precompile`/`hip-nvidia-precompile`, conditional `subdir('kernel')`, generated `gsthip-config.h` macros (`HIP_AMD_PRECOMPILED`, `HIP_NVIDIA_PRECOMPILED`, `HAVE_GST_CUDA`, `HAVE_GST_HIP_GL`).
- **Dependencies:** `gsthip_dep` required; optional `gstcuda_dep`, `gsthip_gl_dep`; tool discovery for `hipcc`/`nvcc`.
- **Integration role:** Produces `gsthip` plugin shared library and wires generated kernel blobs when available.
- **Risks:** If precompile tools unavailable, runtime compilation path must work at runtime; cross-build disables precompile path.
- **Study notes:** `subdir_done()` when `gsthip_dep` missing fully disables this plugin subtree.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/plugin.cpp`
- **Purpose:** Plugin entrypoint; registers HIP elements conditionally.
- **Important symbols/config:** `plugin_init`, unconditional registration of `hipupload`/`hipdownload` when a HIP device can be created, conditional registration of `hipconvertscale`/`hipconvert`/`hipscale`/`hipcompositor` only when `texture2d-support` and HIP RTC library are available.
- **Dependencies:** Element classes from memorycopy, convertscale, compositor; HIP device and RTC loader.
- **Integration role:** Runtime feature gate for which HIP elements appear in registry.
- **Risks:** If device creation fails, function returns `TRUE` with no elements registered (plugin present but effectively inactive).
- **Study notes:** Status messages are added to plugin metadata for missing texture2D or runtime compiler, useful for diagnostics.

